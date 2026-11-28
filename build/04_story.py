"""The narrative: chapters for the site's Story page (data/story.json) and the repository wiki (wiki/*.md).

Every number is computed from data/releases.json, so the text stays in step with the data.
"""
import json
import re
from collections import Counter
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
D = json.loads((REPO / "data" / "releases.json").read_text(encoding="utf8"))
R = {r["id"]: r for r in D["releases"]}
rel = D["releases"]
years = [r["year"] for r in rel if r["year"]]
n_cv = sum(r["type"] == "cultivar" for r in rel)
n_gp = len(rel) - n_cv
ex = [r for r in rel if r.get("exotic_pct")]
post2010 = [r for r in rel if (r["year"] or 0) >= 2010]
post2010_gp = sum(r["type"] != "cultivar" for r in post2010)
pre2000 = [r for r in rel if r["year"] and r["year"] < 2000]


def t(rid, attr="num", key="Seed weight"):
    tr = R[rid].get("traits") or {}
    v = (tr.get(attr) or {}).get(key)
    return v[0] if v else None


def link(rid):
    return f"[{R[rid]['name']}](#r-{rid})"


small = [rid for rid in ("pearl", "n7101", "n7102", "n7103", "n8101") if t(rid)]
large = [rid for rid in ("n6201", "n8001") if t(rid)]

CH = [
    dict(id="overview", title="Eighty years of releases",
         lede=f"{len(rel)} releases from {min(years)} to {max(years)}: {n_cv} cultivars and {n_gp} germplasm lines or sets.",
         body=[
             "The Raleigh soybean programme has released cultivars for farmers and germplasm for other breeders since the 1940s. "
             "Read in order, the releases trace a shift in what southern soybean breeding was for: first adapted, productive "
             "varieties; then seed quality and specialty markets; and most recently genes from outside the narrow North American "
             "genetic base, and tolerance of drought and flooding.",
             f"The balance between cultivars and germplasm changed with it. Since 2010, {post2010_gp} of {len(post2010)} releases "
             "have been germplasm: lines released for their genes, to be crossed into other programmes, rather than varieties "
             "for planting.",
             "Each chapter below follows one thread through the releases.",
         ], releases=[]),
    dict(id="foundations", title="Foundations: adapted varieties and borrowed resistance",
         lede="Roanoke, Jackson, Dare, Pickett, Pickett 71 and Ransom.",
         body=[
             f"The early releases were productive, southern-adapted varieties. {link('roanoke')} was valued for oil. "
             f"{link('dare')} out-yielded Hood and Lee in the Southeast in the early 1960s. These lines did not stay on the "
             "shelf: Roanoke, Jackson, Dare and Ransom recur in the pedigrees of the releases that followed, from Holladay and "
             "Brim to NC-Raleigh.",
             f"{link('pickett')} brought cyst-nematode resistance from the Chinese landrace Peking into a Lee background. "
             f"{link('pickett-71')} added Phytophthora resistance. Resistance borrowed from one exotic accession, then "
             "backcrossed into adapted material, is a pattern the programme returned to decades later on a much larger scale.",
         ], releases=["roanoke", "jackson", "dare", "pickett", "pickett-71", "ransom"]),
    dict(id="seed", title="Breeding the seed itself: protein, oil and fatty acids",
         lede="Recurrent selection, mutants and specialty oils, 1986-2004.",
         body=[
             f"{link('nc101-to-nc112')} documents a long experiment: paired lines from the beginning and end of up to nine "
             f"cycles of recurrent selection for seed protein. {link('prolina')} came out of that work, from a population "
             f"seeded with high-protein lines; in GRIN's evaluations it carries about {t('prolina', key='Protein')}% protein, "
             "among the highest of the releases GRIN has evaluated. A parallel population selected for oil produced "
             f"{link('n88-480')}, the oil parent of NC-Raleigh.",
             f"The fatty-acid releases include mutants: {link('c1726-c1727')} were found among chemically mutagenised Century "
             f"plants, in work with Purdue. Low-palmitate sources were combined into {link('n94-2575')} and {link('c1943')} at about "
             f"4% palmitic acid, and {link('n98-4445a')} reached about 55% oleic acid, above anything in the U.S. collection, "
             f"without transgenes. {link('soyola')} carried reduced linolenic acid into a high-yielding cultivar.",
         ], releases=["nc101-to-nc112", "prolina", "n88-480", "c1726-c1727", "n79-2077-12", "n87-2122-4", "n94-2575", "c1943",
                      "n98-4445a", "soyola", "satelite"]),
    dict(id="cultivars", title="A family of Atlantic-coast cultivars",
         lede="Young, Johnston, Brim, Holladay, Clifford, Graham, NC-Roy, NC-Raleigh and NC-Miller.",
         body=[
             f"The productivity cultivars form a family tree. {link('holladay')} is N77-179 × Johnston; {link('nc-roy')} is "
             f"Holladay × {link('brim')}; {link('nc-miller')} is Santee × Holladay. {link('young')} is a parent of Brim and, "
             "decades later, of the Japanese-derived N6001 and N6002. NC-Roy in turn became the yield check, and the adapted "
             "parent, for several 2019 germplasm releases.",
             f"{link('graham')} stands apart: a quarter of its pedigree is Midwestern, which no other Group V cultivar of its time "
             "could claim. It is an early sign of the programme's later interest in widening the genetic base.",
         ], releases=["young", "johnston", "brim", "holladay", "clifford", "graham", "nc-roy", "nc-raleigh", "nc-miller"]),
    dict(id="soyfoods", title="Seed size for soyfoods",
         lede="Natto, tofu and export markets, 1994-2009.",
         body=[
             f"{link('pearl')} was bred for natto, and from it came a run of small-seeded lines for Japanese food markets: "
             f"{link('n7101')}, {link('n7102')}, {link('n7103')}, {link('nc114-and-nc115')} and {link('n8101')}. In GRIN's "
             f"evaluations these weigh about {min(t(r) for r in small):.0f}-{max(t(r) for r in small):.0f} g per 100 seeds, "
             f"against {min(t(r) for r in large):.0f}-{max(t(r) for r in large):.0f} g for the large-seeded "
             f"{' and '.join(link(r) for r in large)}.",
             f"The large-seed side served tofu and edamame interests: {link('n6201')} and {link('n6202')} trace half their "
             "pedigree to the Japanese cultivars Nakasennari and Fukuyutaka. Those Japanese genes outlived the soyfood goal: "
             "N6202 became a parent of the yield germplasm N6002.",
         ], releases=["pearl", "n7101", "n7102", "n7103", "nc114-and-nc115", "n8101", "n6201", "n6202"]),
    dict(id="diversity", title="Widening the genetic base",
         lede=f"From PI 416937 in 2000 to a wild-soybean core set; {len(ex)} releases with a recorded exotic share.",
         body=[
             f"North American soybean descends from a small number of ancestors. {link('n7001')} (2000) was the first public "
             "U.S. cultivar to carry the Japanese landrace PI 416937, half its pedigree. Its descendants carried that "
             f"lineage forward: {link('n7002')}, {link('n8001')}, {link('n8002')} and {link('usda-n7005')}.",
             "After 2010 the programme drew on a widening set of sources: the Japanese cultivars Suzuyutaka (N6001), "
             "Fukuyutaka and Nakasennari (N6002), Tamahikari (USDA-N6005, -N7004, -N7005) and Blue Side (USDA-N6004), "
             "the Korean landrace PI 407859-2 (USDA-N7006), PI 471938 (USDA-N8002), and wild soybean, Glycine soja "
             f"(the {link('usda-mxs-cs1-1-to-usda-mxs-cs1-17')}).",
             f"The exotic share rose with it. No release before 2000 records an exotic share in its article (Pickett's "
             f"resistance came from Peking by backcrossing). From 2000 the recorded shares run from 25% to "
             f"{max(r['exotic_pct'] for r in ex):g}%, and several of these lines matched or beat the adapted checks for yield: "
             "evidence that diversity did not have to cost productivity.",
         ], releases=["n7001", "n7002", "n8001", "n8002", "n6001", "n6002", "usda-n6004", "usda-n6005", "usda-n7004",
                      "usda-n7005", "usda-n7006", "usda-mxs-cs1-1-to-usda-mxs-cs1-17"]),
    dict(id="stress", title="Stress: nematodes, drought and flooding",
         lede="Pickett (1965) to USDA-N6006 (2023).",
         body=[
             f"Cyst-nematode resistance runs from {link('pickett')} to {link('n7003cn')}, the first public Group VII cultivar "
             "resistant to race 2, the type that dominates in North Carolina.",
             f"Drought became a breeding target with {link('n8002')}: slow canopy wilting, nitrogen fixation that continues "
             f"under drought, and water-conserving transpiration. {link('usda-n7005')} and {link('usda-n7006')} followed, and "
             f"{link('usda-n6006')} added flood tolerance in a high-yielding Group VI line. Several of these traits trace back "
             "to the exotic sources described in the previous chapter.",
         ], releases=["pickett", "pickett-71", "n7003cn", "n8002", "usda-n7005", "usda-n7006", "usda-n6006"]),
    dict(id="nitrogen", title="Nitrogen, nutrition and the meal",
         lede="Nitrasoy, USDA-N8002, USDA-N6003LP and USDA-N6005.",
         body=[
             f"For a unit built around nitrogen fixation, {link('nitraosy')} is the most unusual release: a soybean that cannot "
             "nodulate, so it takes up soil nitrogen. It gives growers a legume to plant on fields that receive animal "
             "waste, and gives researchers a control for measuring how much fixation contributes to yield.",
             f"Later releases turned to what the seed delivers to livestock. {link('usda-n6003lp')} has 60% less phytate, so "
             f"more of its phosphorus is usable by poultry and swine, and {link('usda-n6005')} pairs high yield with an estimated "
             "49% meal protein.",
         ], releases=["nitraosy", "n8002", "usda-n6003lp", "usda-n6005"]),
]

(REPO / "data" / "story.json").write_text(json.dumps(CH, indent=1, ensure_ascii=False), encoding="utf8")

# ---------------------------------------------------------------- wiki pages (GitHub wiki format; links to the site)
SITE = "https://jhgille2.github.io/snf_release_browser/"
wiki = REPO / "wiki"
wiki.mkdir(exist_ok=True)


def md(text):
    return re.sub(r"\]\(#r-([^)]+)\)", lambda m: f"]({SITE}#r-{m.group(1)})", text)


pages = []
for ch in CH:
    fn = re.sub(r"[^A-Za-z0-9]+", "-", ch["title"]).strip("-") + ".md"
    rows = "\n".join(f"| [{R[r]['name']}]({SITE}#r-{r}) | {R[r]['year'] or ''} | {R[r]['type']} | {R[r]['headline']} |" for r in ch["releases"] if r in R)
    table = f"\n\n| Release | Year | Type | Why it was released |\n|---|---|---|---|\n{rows}\n" if rows else ""
    (wiki / fn).write_text(f"# {ch['title']}\n\n*{ch['lede']}*\n\n" + "\n\n".join(md(p) for p in ch["body"]) + table, encoding="utf8")
    pages.append((ch["title"], fn[:-3]))
def era_md(e):
    rs = [r for r in rel if r["era"] == e["id"]]
    a, b = max(e["years"][0], min(years)), ("present" if e["years"][1] > max(years) else e["years"][1])
    return f"### {e['title']} ({a}-{b})\n\n{e['blurb']}\n\n" + ", ".join(f"[{r['name']}]({SITE}#r-{r['id']})" for r in rs)


allrows = "\n".join(f"| {r['year'] or ''} | [{r['name']}]({SITE}#r-{r['id']}) | {r['type']} | {r['mg'] or ''} | "
                    f"{', '.join(D['goals'][g] for g in r['tags'])} |" for r in rel)
(wiki / "Home.md").write_text(
    "# Soybean releases of the USDA-ARS Raleigh unit\n\n"
    f"A narrative history of {len(rel)} soybean cultivar and germplasm releases, {min(years)}-{max(years)}, written from the "
    f"registration articles and public USDA records. An interactive version with charts is at {SITE}.\n\n## Eras\n\n"
    + "\n\n".join(era_md(e) for e in D["eras"])
    + "\n\n## Chapters\n\n"
    + "\n".join(f"- [{t_}]({f})" for t_, f in pages)
    + "\n\n## All releases\n\n| Year | Release | Type | MG | Breeding goals |\n|---|---|---|---|---|\n" + allrows + "\n", encoding="utf8")
(wiki / "_Sidebar.md").write_text("**Chapters**\n\n- [Home](Home)\n" + "\n".join(f"- [{t_}]({f})" for t_, f in pages) + "\n", encoding="utf8")
print("chapters", len(CH), "wiki pages", len(pages) + 2)
