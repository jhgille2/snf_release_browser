"""Merge curated exhibit text, citations and public GRIN data into site/data/releases.json.

Also writes ../snf_release_work/table_check.md: places where the unit's draft release table differs from the
registration articles (private, for the table's authors).
"""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
WORK = REPO.parent / "snf_release_work"
sys.path.insert(0, str(REPO / "build"))
from curated import C, ERAS, GOALS, LINEAGE  # noqa: E402

roster = json.loads((WORK / "roster.json").read_text(encoding="utf8"))
public = json.loads((WORK / "public.json").read_text(encoding="utf8"))
EXPLORER = "https://jhgille2.github.io/soybase_grin_pedigree_explorer/"

PH_CAT = ["Maturity group", "Stem termination type", "Flower color", "Pubescence color", "Pod color", "Hilum color", "Seed coat color", "Seed coat luster"]
PH_NUM = {"Protein": "% of seed dry weight", "Oil": "% of seed dry weight", "Seed weight": "g per 100 seeds", "Height": "cm",
          "Yield": "Mg/ha", "Lodging": "score, 1 erect to 5 prostrate", "Oleic": "% of oil", "Linolenic": "% of oil", "Palmitic": "% of oil"}


def pheno(obs):
    by = defaultdict(list)
    for cat, desc, val, study in obs:
        by[(cat, desc.lower())].append((val, study))
    out = dict(cat={}, num={}, resistant=[], studies=len({o[3] for o in obs if o[3]}))
    for d in PH_CAT:
        vals = [v for (c, dd), vs in by.items() if dd == d.lower() for v, _ in vs]
        if vals:
            v = max(set(vals), key=vals.count)
            v = v.split(" - ", 1)[1] if " - " in v else v
            v = re.sub(r"^MATURITY GROUP\s*", "", v, flags=re.I) if d == "Maturity group" else v[:1].upper() + v[1:].lower()
            out["cat"][d] = v
    for d, unit in PH_NUM.items():
        xs = []
        for (c, dd), vs in by.items():
            if dd == d.lower():
                for v, _ in vs:
                    try:
                        xs.append(float(v))
                    except ValueError:
                        pass
        if xs:
            out["num"][d] = [round(sum(xs) / len(xs), 1), len(xs), unit]
    for (c, dd), vs in by.items():
        if c.upper() in ("DISEASE", "NEMATODE", "INSECT") and re.match(r"^\s*(?:R|MR|HR)\b", vs[0][0]):
            out["resistant"].append(dd[:1].upper() + dd[1:])
    return out


def era_of(y):
    for e in ERAS:
        if y and e["years"][0] <= y <= e["years"][1]:
            return e["id"]
    return None


seen, out, notes = set(), [], []
for r in roster:
    rid = r["id"]
    if rid in seen:
        continue
    seen.add(rid)
    c = C.get(rid)
    if not c:
        print("no curated entry for", rid)
        continue
    x, z = r["roster"], r.get("zotero") or {}
    pub_year = int(x["Year Published"]) if x.get("Year Published", "").isdigit() else (int(z["year"]) if z.get("year", "").isdigit() else None)
    year = c.get("released") or pub_year
    recs = public.get(rid, [])
    obs = [o for g in recs for o in g.get("obs", [])]
    reg = re.sub(r"\s+", " ", x.get("Reg. No.", "")).replace("‐", "-").strip()
    regs = re.findall(r"\b(?:CV|GP|PL)-\s?\d+|Reg\.\s*no\.?\s*\d+", reg, flags=re.I)
    doi = (z.get("doi") or "").strip()
    rec = dict(id=rid, name=c["name"], type=c["type"], year=year, year_published=pub_year, era=era_of(year),
               mg=c.get("mg"), exotic_pct=c.get("exotic_pct"), exotic=c.get("exotic", ""), tags=c["tags"],
               headline=c["headline"], story=c["story"], firsts=c.get("firsts", []), results=c.get("results", []),
               doc=c["doc"], reg=", ".join(regs) if regs else reg[:40],
               accessions=[dict(accid=g["accid"], name=g.get("cultivar") or "", url=g["url"], pedigree=g.get("pedigree", ""),
                                origin=g.get("origin", ""), soysnp50k=g.get("soysnp50k", False),
                                explorer=(EXPLORER + "#" + g["explorer_id"]) if g.get("explorer_id") else None) for g in recs],
               traits=pheno(obs) if obs else None,
               described=dict(flower_pubescence=x.get("FC/PC", ""), hilum=" ".join(x.get("HILUM", "").split()), seed_coat=x.get("Seed Coat", "")),
               citation=dict(title=z.get("title") or x.get("Release Title", ""), journal=z.get("journal", ""), volume=z.get("volume", ""),
                             pages=z.get("pages", ""), year=pub_year, authors=x.get("Breeder", "").replace("..", ".").replace(" .", "."),
                             doi=doi or None) if (z or x.get("Release Title")) else None)
    out.append(rec)

    # differences between the draft table and the article-based values (private note)
    tmg = x.get("MG", "").strip()
    amg = (c.get("mg") or "").split(" ")[0]
    roman = {"III": "3", "IV": "4", "V": "5", "VI": "6", "VII": "7", "VIII": "8"}
    if tmg and amg in roman and roman[amg] not in tmg:
        notes.append(f"| {c['name']} | MG | {tmg} | {c['mg']} |")
    tex = x.get("% EXOTIC", "").strip()
    if c.get("exotic_pct") is not None and tex and abs(float(re.sub(r'[^\d.]', '', tex) or 0) - c["exotic_pct"]) > 1:
        notes.append(f"| {c['name']} | % exotic | {tex} | {c['exotic_pct']} ({c.get('exotic', '')}) |")
    if c.get("exotic_pct") is not None and not tex:
        notes.append(f"| {c['name']} | % exotic | (blank) | {c['exotic_pct']} ({c.get('exotic', '')}) |")
    if not doi and c["doc"] == "none":
        notes.append(f"| {c['name']} | registration PDF | not in Zotero collection | add the PDF to fill in this exhibit |")

out.sort(key=lambda r: (r["year"] or 0, r["name"]))
site = REPO / "data"
site.mkdir(parents=True, exist_ok=True)
(site / "releases.json").write_text(json.dumps(dict(goals=GOALS, eras=ERAS, lineage=[dict(parent=a, child=b, via=v) for a, b, v in LINEAGE], releases=out), indent=1, ensure_ascii=False), encoding="utf8")
(WORK / "table_check.md").write_text(
    "# Draft release table vs registration articles\n\nValues on the website come from the articles. Rows below differ.\n\n"
    "| Release | Field | Draft table | Article |\n|---|---|---|---|\n" + "\n".join(notes) + "\n", encoding="utf8")
print("releases", len(out), "with traits", sum(1 for r in out if r["traits"]), "with DOI", sum(1 for r in out if r["citation"] and r["citation"]["doi"]),
      "in explorer", sum(1 for r in out if any(a["explorer"] for a in r["accessions"])))
print("\n".join(notes))
