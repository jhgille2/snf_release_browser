"""Public data for each release: GRIN-Global passport and observations, SoySNP50K presence, pedigree-explorer link.

Reads ../snf_release_work/roster.json; writes ../snf_release_work/public.json  {release id: {...}}
"""
import html
import json
import re
import time
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
WORK = REPO.parent / "snf_release_work"
TRIO = REPO.parent / "QTL Legacy liftover" / "trio_survey"
UA = "Mozilla/5.0 (soybean release history research script)"
roster = json.loads((WORK / "roster.json").read_text(encoding="utf8"))


def pis_of(txt):
    """'PI 689053 to PI 689069', 'PI 640432, PI 640433', 'PI 532833' -> list of 'PI 532833' strings"""
    t = txt.replace("\xa0", " ").upper()
    out = []
    for a, b in re.findall(r"PI\s*(\d{5,6})\s*(?:TO|-|–)\s*(?:PI\s*)?(\d{5,6})", t):
        out += [f"PI {n}" for n in range(int(a), int(b) + 1)]
    for n, suf in re.findall(r"PI\s*(\d{5,6})\s*([A-Z]?)\b", t):
        s = f"PI {n}" + (f" {suf}" if suf else "")
        if s not in out:
            out.append(s)
    return out


def cells(row):
    return [re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", c))).strip() for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", row, re.S)]


def span(t, ident):
    m = re.search(r'id="MainContent_%s"[^>]*>(.*?)</span>' % ident, t, flags=re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", m.group(1)))).strip() if m else ""


def grin(accid):
    url = "https://npgsweb.ars-grin.gov/gringlobal/accessiondetail?" + urllib.parse.urlencode({"accid": accid})
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Encoding": "identity"})
            t = urllib.request.urlopen(req, timeout=60).read().decode("utf8", "replace")
            break
        except Exception:  # noqa: BLE001
            time.sleep(3 * (attempt + 1))
    else:
        return None
    rec = dict(accid=accid, url=url, cultivar=span(t, "ctrlSum_lblCultivar").strip("'"), origin=span(t, "ctrlSum_lblOrigin"),
               received=span(t, "ctrlSum_lblReceived"), status=span(t, "ctrlSum_lblStatus"), pedigree=span(t, "ctrlPedigree_lblDesc"))
    i = t.find('id="MainContent_ctrlObservation_pnlObservations"')
    obs = []
    if i >= 0:
        j = t.find('role="tabpanel"', i + 100)
        for r in re.findall(r"<tr[^>]*>(.*?)</tr>", t[i: j if j > 0 else len(t)], re.S):
            c = cells(r)
            if len(c) >= 6 and c[0] != "Category":
                obs.append([c[0], re.sub(r'^.*">', "", c[1]), c[3], c[5]])
    rec["obs"] = obs
    time.sleep(0.4)
    return rec


samples = set((TRIO / "work" / "G50k_samples.txt").read_text().split())
graph = json.loads((TRIO / "explorer" / "graph.json").read_text(encoding="utf8"))
in_graph = {n.get("accid"): n["id"] for n in graph["nodes"] if n.get("genotyped")}

# fallback: releases without a listed accession number are looked up by name in the GRIN scrape
by_name = {}
for line in open(TRIO / "data_raw" / "grin" / "grin_accessions.jsonl", encoding="utf8"):
    g = json.loads(line)
    for nm in [g.get("cultivar")] + [x.get("name") for x in g.get("names", [])]:
        if nm and g.get("accid"):
            by_name.setdefault(re.sub(r"[^A-Z0-9]", "", nm.upper()), set()).add(g["accid"])


def by_names(r):
    g = r["roster"]["Genotype"]
    m = re.match(r"^NC\s?(\d+)\s+to\s+NC\s?(\d+)$", g, flags=re.I)
    names = [f"NC{k}" for k in range(int(m.group(1)), int(m.group(2)) + 1)] if m else [g, g.replace("Satelite", "Satellite")]
    out = []
    for nm in names:
        out += sorted(by_name.get(re.sub(r"[^A-Z0-9]", "", nm.upper()), []))[:1]
    return out


jobs = []
for r in roster:
    pis = pis_of(r["roster"].get("Grin Acc ID", "")) or by_names(r)
    for pi in pis:
        jobs.append((r["id"], pi))
print("accessions to fetch", len(jobs))
with ThreadPoolExecutor(6) as ex:
    got = list(ex.map(lambda j: (j[0], grin(j[1])), jobs))

out = {}
for rid, rec in got:
    if not rec:
        continue
    pid = rec["accid"].replace(" ", "")
    rec["soysnp50k"] = pid in samples or any(s.startswith(pid + "-") for s in samples)
    rec["explorer_id"] = in_graph.get(rec["accid"])
    out.setdefault(rid, []).append(rec)
(WORK / "public.json").write_text(json.dumps(out, indent=1), encoding="utf8")
print("releases with GRIN records", len(out), "accessions", sum(len(v) for v in out.values()),
      "in SoySNP50K", sum(r["soysnp50k"] for v in out.values() for r in v), "in explorer", sum(bool(r["explorer_id"]) for v in out.values() for r in v))
for r in roster:
    if r["id"] not in out:
        print("no GRIN record:", r["roster"]["Genotype"], "|", r["roster"].get("Grin Acc ID"))
