"""Roster of unit releases, matched to their registration PDFs in Zotero; PDF text extracted to a private folder.

Inputs (local, not published):
  - the unit's release table (xlsx), used only as the roster/index of releases
  - Zotero collections "SNF/All unit releases" and "SNF/Diversity releases" (registration articles)
Outputs:
  - ../snf_release_work/roster.json      roster rows + matched Zotero item (title, DOI, year, pdf path)
  - ../snf_release_work/text/<id>.txt    full text of each registration PDF (private; never committed)
"""
import json
import os
import re
import shutil
import sqlite3
import sys
from pathlib import Path

import pandas as pd
from pypdf import PdfReader

REPO = Path(__file__).resolve().parents[1]
WORK = REPO.parent / "snf_release_work"
(WORK / "text").mkdir(parents=True, exist_ok=True)
XLSX = Path(sys.argv[1]) if len(sys.argv) > 1 else WORK / "releases.xlsx"
ZOT = Path.home() / "Zotero"


def clean(x):
    if pd.isna(x):
        return ""
    s = str(x).replace("\xa0", " ").replace("�", "'")
    return re.sub(r"[ \t]+", " ", s).strip()


raw = pd.read_excel(XLSX, header=None)
hdr = [clean(h).replace("\n", " ") for h in raw.iloc[1]]
rows = []
for i in range(2, len(raw)):
    r = {h: clean(v) for h, v in zip(hdr, raw.iloc[i])}
    if r.get("Genotype"):
        rows.append(r)
print("roster rows", len(rows))

# ---------------------------------------------------------------- Zotero items in the release collections
tmp = WORK / "zotero_copy.sqlite"
shutil.copy2(ZOT / "zotero.sqlite", tmp)
db = sqlite3.connect(tmp)
cols = {cid: (name, parent) for cid, name, parent in db.execute("select collectionID, collectionName, parentCollectionID from collections")}


def cpath(cid):
    out = []
    while cid:
        name, cid = cols[cid]
        out.append(name)
    return "/".join(reversed(out))


want = [cid for cid in cols if cpath(cid) in ("SNF/All unit releases", "SNF/Diversity releases")]


def field(item, name):
    r = db.execute("select v.value from itemData d join fields f on d.fieldID=f.fieldID join itemDataValues v on d.valueID=v.valueID "
                   "where d.itemID=? and f.fieldName=?", (item, name)).fetchone()
    return r[0] if r else ""


zitems = {}
for cid in want:
    for (it,) in db.execute("select itemID from collectionItems where collectionID=?", (cid,)):
        att = db.execute("select i.key, a.path from itemAttachments a join items i on a.itemID=i.itemID "
                         "where a.parentItemID=? and a.contentType='application/pdf'", (it,)).fetchall()
        pdf = None
        for key, p in att:
            if p and p.startswith("storage:"):
                cand = ZOT / "storage" / key / p.split(":", 1)[1]
                if cand.exists():
                    pdf = cand
                    break
        zitems[it] = dict(title=re.sub(r"<[^>]+>", "", field(it, "title")), doi=field(it, "DOI").replace("https://doi.org/", ""),
                          year=field(it, "date")[:4], journal=field(it, "publicationTitle"), volume=field(it, "volume"),
                          pages=field(it, "pages"), pdf=str(pdf) if pdf else None)
print("zotero items", len(zitems), "with pdf", sum(1 for z in zitems.values() if z["pdf"]))


def key(s):
    return re.sub(r"[^A-Z0-9]", "", s.upper())


ALIAS = {"NITRAOSY": ["Nitrasoy"], "USDAMXSCS11": ["core set-1", "coreset1"]}   # roster spelling -> title wording


def names_of(r):
    out = {r["Genotype"]}
    for k, v in ALIAS.items():
        if key(r["Genotype"]).startswith(k):
            out |= set(v)
    out |= {x.strip() for x in re.split(r"[,;/\n]", r.get("ID Prior to Releasing", "")) if x.strip()}
    return {key(x) for x in out if len(key(x)) >= 3}


def match(r):
    """the Zotero item whose title names this release (and, if several, the year closest to publication)"""
    ks = names_of(r)
    yr = r.get("Year Published", "")
    best = []
    for it, z in zitems.items():
        tk = key(z["title"])
        hit = [k for k in ks if k in tk]
        # range titles such as 'NC-101 to NC-112'
        m = re.search(r"NC-?(\d+) TO NC-?(\d+)", z["title"].upper())
        g = re.match(r"^NC-?(\d+)$", r["Genotype"].upper())
        if m and g and int(m.group(1)) <= int(g.group(1)) <= int(m.group(2)):
            hit = [r["Genotype"]]
        if hit:
            best.append((max(len(h) for h in hit), -abs(int(z["year"] or 0) - int(yr or 0)) if yr.isdigit() and z["year"].isdigit() else 0, it))
    if not best:
        return None
    best.sort(reverse=True)
    return best[0][2]


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


out = []
for r in rows:
    it = match(r)
    z = zitems.get(it) if it else None
    rec = dict(id=slug(r["Genotype"]), roster=r, zotero=z)
    if z and z["pdf"]:
        tf = WORK / "text" / f"{rec['id']}.txt"
        if not tf.exists():
            try:
                txt = "\n".join((p.extract_text() or "") for p in PdfReader(z["pdf"]).pages)
            except Exception as e:  # noqa: BLE001
                txt = ""
                print("pdf failed", r["Genotype"], e)
            tf.write_text(txt, encoding="utf8")
        rec["text_chars"] = tf.stat().st_size
    out.append(rec)
    print(f"{r['Genotype'][:22]:22s} {r.get('Year Published', ''):5s} -> {(z['title'][:60] if z else '-- no Zotero item --'):60s} {'PDF' if z and z['pdf'] else ''}")

(WORK / "roster.json").write_text(json.dumps(out, indent=1), encoding="utf8")
print("matched", sum(1 for o in out if o["zotero"]), "with text", sum(1 for o in out if o.get("text_chars", 0) > 2000))
