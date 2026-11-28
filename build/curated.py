"""Curated exhibit content for each release, written from the registration articles (or, where the article is not
available, kept to what public GRIN-Global records and the release's registration number support).

Fields
  name, type ('cultivar' | 'germplasm' | 'germplasm set'), released (year of release, from the article when stated),
  mg (maturity group as stated in the article), exotic_pct (exotic share of pedigree, from the article),
  exotic (sources), tags (breeding goals), headline (one line), story (a few sentences), firsts, results,
  doc ('article' if the registration article was read, 'none' if it was not available)
Text is paraphrased; numbers are as reported in the articles.
"""

GOALS = {
    "yield": "Yield and adaptation",
    "exotic": "Exotic and wild germplasm",
    "oil": "Seed oil",
    "protein": "Seed protein and meal",
    "fatty": "Fatty-acid profile",
    "food": "Soyfoods and seed size",
    "disease": "Disease resistance",
    "nematode": "Nematode resistance",
    "stress": "Drought and flood tolerance",
    "nfix": "Nitrogen fixation",
    "nutrition": "Feed nutrition",
    "research": "Research populations and genetic stocks",
}

ERAS = [
    dict(id="foundations", title="Foundations", years=(1940, 1979),
         blurb="Southern adaptation, seed oil, and the first cyst-nematode resistance borrowed from the Chinese landrace Peking."),
    dict(id="quality", title="Quality and productivity", years=(1980, 1999),
         blurb="High-yielding Group V-VI cultivars for the Atlantic coast, long-term recurrent selection for protein and oil, and the start of fatty-acid breeding."),
    dict(id="diversity", title="New genes, new markets", years=(2000, 2009),
         blurb="The Japanese landrace PI 416937 enters the cultivar pool, small- and large-seeded lines for soyfoods, and specialty oils."),
    dict(id="exotic", title="Exotic genomes and stress", years=(2010, 2030),
         blurb="Japanese, Korean and wild soybean pedigrees, drought and flood tolerance, cyst-nematode race 2, protein meal and low phytate."),
]

C = {
    "usda-n6006": dict(
        name="USDA-N6006", type="germplasm", released=2023, mg="VI (early)", tags=["stress", "yield", "oil"], doc="article",
        headline="Flood tolerance, high yield and lodging resistance in one early Group VI line.",
        story="Selected from N05-741 × N05-196, USDA-N6006 held its yield level with the region's best lodging-resistant checks while "
              "standing up to repeated flooding tests in North Carolina. It also carries elevated seed oil.",
        firsts=["First publicly released Group VI germplasm combining flood tolerance with high yield, lodging resistance and elevated oil"],
        results=["3393 kg/ha over 19 Southern Uniform Test environments (2017-2018), level with NC-Dunphy (3427) and NC-Dilday (3475)",
                 "Flooding scores equal to or better than four flood-tolerant controls at V4 and R1 over five years"]),
    "usda-n7006": dict(
        name="USDA-N7006", type="germplasm", released=2023, mg="VII", exotic_pct=37.5,
        exotic="PI 416937 (Japan) 12.5%, PI 407859-2 (South Korea) 25%", tags=["stress", "exotic", "yield"], doc="article",
        headline="Drought tolerance from a Korean landrace never before used in North American breeding.",
        story="A cross of breeding lines TCPR01-83 and N01-11136, USDA-N7006 brings in 25% of its pedigree from the South Korean "
              "landrace PI 407859-2 and 12.5% from the Japanese landrace PI 416937, with drought tolerance and near-check yield.",
        firsts=["First North American soybean release derived from PI 407859-2"],
        results=["Tested in 57 environments across the Southeast, 2015-2021"]),
    "usda-n7005": dict(
        name="USDA-N7005", type="germplasm", released=2021, mg="VII (early)", exotic_pct=62.5,
        exotic="Tamahikari (Japan) 50%, PI 416937 (Japan) 12.5%", tags=["exotic", "yield", "stress", "oil"], doc="article",
        headline="Five-eighths Japanese pedigree, and it out-yielded the checks.",
        story="USDA-N7002 crossed with the Japanese cultivar Tamahikari: a line whose pedigree is mostly outside the historical "
              "U.S. genetic base, yet it yielded above the checks in both the Diversity and Uniform trials.",
        firsts=["Second U.S. public release derived from Tamahikari"],
        results=["108% of check yield (p < 0.05) across 13 Diversity Trial and 19 Uniform Test environments"]),
    "usda-n6005": dict(
        name="USDA-N6005", type="germplasm", released=2021, mg="VI (early)", exotic_pct=25, exotic="Tamahikari (Japan) 25%",
        tags=["protein", "yield", "exotic"], doc="article",
        headline="High yield and high meal protein together, a combination breeders rarely get.",
        story="A quarter Tamahikari, USDA-N6005 matched or slightly beat the Group VI checks for yield, stood better than them, "
              "and carried about three percentage points more seed protein.",
        firsts=["First Group VI release derived from Tamahikari"],
        results=["102-103% of NC-Dunphy, NC-Dilday and NC-Roy in the Southern Uniform Tests (2017-2018)",
                 "Seed protein 424 g/kg vs 392 and 383 g/kg for NC-Dunphy and NC-Dilday; estimated meal protein 49.0%",
                 "Lodging 1.5 vs 2.5-2.6 for the checks"]),
    "usda-n6004": dict(
        name="USDA-N6004", type="germplasm", released=2019, mg="VI (late)", exotic_pct=50, exotic="Blue Side (Japan) 50%",
        tags=["exotic", "yield", "food"], doc="article",
        headline="Half of its genes from the large-seeded Japanese cultivar Blue Side.",
        story="Bred to widen the genetic base, USDA-N6004 kept the yield and maturity of its adapted parent NC-Roy while "
              "adding Blue Side's large seed.",
        firsts=["First U.S. release derived from Blue Side"],
        results=["99% of NC-Roy over 35 Uniform Test environments, 2 days earlier, 3.9 g heavier per 100 seeds"]),
    "usda-n7004": dict(
        name="USDA-N7004", type="germplasm", released=2019, mg="VII (late)", exotic_pct=25, exotic="Tamahikari (PI 423897, Japan) 25%",
        tags=["protein", "exotic", "yield"], doc="article",
        headline="Elevated protein from a Tamahikari-derived parent, at near-check yield.",
        story="From NTCPR01-163 (Dillon × Tamahikari) × N03-832, USDA-N7004 combines good yield with seed protein above "
              "the Group VII checks.",
        results=["97% and 94% of N7003CN and NC-Wilder over 27 Uniform Test environments", "Seed protein 421 g/kg"]),
    "usda-mxs-cs1-1-to-usda-mxs-cs1-17": dict(
        name="USDA-Max × Soja Core Set-1", type="germplasm set", released=2017, mg="VII and earlier", exotic_pct=50,
        exotic="G. soja PI 366122 50% by pedigree", tags=["exotic", "research"], doc="article",
        headline="Seventeen sister lines that together carry almost all of a wild soybean genome.",
        story="Lodging-resistant N7103 crossed with wild soybean PI 366122 produced a family of breeding lines released as a set, "
              "so that breeders could draw on wild alleles without starting from the wild plant.",
        firsts=["Wild soybean alleles packaged as an adapted core set for North American breeding"],
        results=["Individual lines carry 21-40% wild-soybean alleles (2455 SNPs)",
                 "5, 10 and 17 lines capture 83%, 98% and 99% of the wild-derived alleles"]),
    "usda-n6003lp": dict(
        name="USDA-N6003LP", type="germplasm", released=2019, mg="VI (early)", tags=["nutrition", "yield"], doc="article",
        headline="Low-phytate seed for better phosphorus use in poultry and swine feed.",
        story="A backcross of the low-phytate donor CX1834 into NC-Roy. Less phytate means more of the seed's phosphorus is "
              "available to monogastric animals and less ends up in manure.",
        results=["60% lower phytate and 4.8 times more inorganic phosphorus than NC-Roy",
                 "About 5 days earlier, larger seed and better lodging resistance than NC-Roy"]),
    "n8002": dict(
        name="USDA-N8002", type="cultivar", released=2015, mg="VIII", exotic_pct=37.5,
        exotic="PI 471938 25%, PI 416937 12.5%", tags=["stress", "exotic", "yield", "nfix"], doc="article",
        headline="Drought resistance for Group VIII: slow wilting and nitrogen fixation that keeps going under stress.",
        story="N7002 × N98-7265. USDA-N8002 wilts slowly, keeps fixing nitrogen in drought, and limits transpiration when the air is "
              "dry, while yielding well across 74 environments.",
        firsts=["First North American Group VIII cultivar with drought resistance and high yield potential",
                "First U.S. release derived from PI 471938"],
        results=["Tested in 74 environments across the southeastern U.S."]),
    "n6002": dict(
        name="N6002", type="germplasm", released=2014, mg="VI", exotic_pct=25, exotic="Fukuyutaka and Nakasennari (Japan) 25%",
        tags=["exotic", "yield"], doc="article",
        headline="Japanese cultivar genes that added yield to Young.",
        story="Young × N6202. A quarter of the pedigree traces to Japanese cultivars Fukuyutaka and Nakasennari, and the line "
              "out-yielded both its parents.",
        results=["8.3% higher yield than Young or N6202 over 39 environments; 97% of NC-Roy"]),
    "n6001": dict(
        name="N6001", type="germplasm", released=2014, mg="VI", exotic_pct=25, exotic="Suzuyutaka (Japan) 25%",
        tags=["exotic", "yield"], doc="article",
        headline="An underused Japanese cultivar, Suzuyutaka, improves an adapted U.S. parent.",
        story="Three-quarters Young and one-quarter Suzuyutaka, N6001 out-yielded Young with comparable protein.",
        firsts=["First release derived from Suzuyutaka"],
        results=["8.9% more yield than Young in the Uniform Tests, with comparable protein"]),
    "nc-miller": dict(
        name="NC-Miller", type="cultivar", released=2011, mg="V (late)", tags=["oil", "yield"], doc="article",
        headline="A high-oil conventional Group V cultivar.",
        story="Santee × Holladay. NC-Miller yielded with the best conventional varieties in North Carolina while carrying more "
              "seed oil than the checks.",
        results=["Seed oil 216 g/kg vs 197-205 g/kg for AG 5606, 5601T and Osage", "Resistant to Soybean mosaic virus"]),
    "n7003cn": dict(
        name="N7003CN", type="cultivar", released=2010, mg="VII", tags=["nematode", "yield"], doc="article",
        headline="The first public Group VII cultivar resistant to cyst nematode race 2.",
        story="Race 2 (HG type 1.2.5.7) is the dominant cyst nematode in North Carolina. N7003CN resists it along with races 1 "
              "and 14, and out-yielded susceptible checks.",
        firsts=["First publicly released Group VII soybean resistant to SCN race 2"],
        results=["11% more yield than Haskell RR and 2% more than N7002 over 46 Uniform Test environments (2005-2009)",
                 "Markers for rhg1, Rhg4 and Rhg5"]),
    "n6202": dict(
        name="N6202", type="germplasm", released=2009, mg="VI", exotic_pct=50, exotic="Nakasennari and Fukuyutaka (Japan) 50%",
        tags=["protein", "food", "exotic", "yield"], doc="article",
        headline="High protein, large seed and a half-Japanese pedigree.",
        story="First aimed at the tofu market, N6202 was released instead as a high-protein, large-seeded parent with a diverse "
              "pedigree and favourable yield.",
        results=["Tested as N01-10974 across the southern states, 2002-2007"]),
    "n8101": dict(
        name="N8101", type="cultivar", released=2008, mg="VIII", tags=["food"], doc="article",
        headline="The smallest-seeded Group VIII cultivar, for soyfoods.",
        story="NC114 × N7101. N8101's seed weight was below every other Group VIII line tested, a trait wanted for natto and "
              "sprout markets, at the cost of commodity-level yield.",
        results=["Lowest 100-seed weight of any Group VIII cultivar or line in its tests (2003-2007)"]),
    "n8001": dict(
        name="N8001", type="cultivar", released=2007, mg="VIII", exotic_pct=25, exotic="PI 416937 (Japan) 25%",
        tags=["yield", "exotic"], doc="article",
        headline="Group VIII yield with a quarter of its genes from a Japanese landrace.",
        story="N7001 × Cook. N8001 carried the PI 416937 lineage into Group VIII at a time when few U.S. cultivars had any exotic "
              "parentage.",
        results=["Determinate Group VIII, adapted to 30-35° N"]),
    "nc114-and-nc115": dict(
        name="NC114 and NC115", type="germplasm", released=2005, mg="VI", tags=["food"], doc="article",
        headline="Small seed in determinate Group VI, as parents for soyfood cultivars.",
        story="Near full sibs from small-seeded parents, including Pearl and a Vance-derived line with a wild or semi-wild ancestor.",
        firsts=["First public U.S. determinate Group VI germplasm with small seed"]),
    "n7002": dict(
        name="N7002", type="cultivar", released=2006, mg="VII", exotic_pct=25, exotic="PI 416937 (Japan) 25%",
        tags=["yield", "exotic"], doc="article",
        headline="High yield and a quarter-exotic pedigree in Group VII.",
        story="N7001 × Cook. N7002 became a workhorse parent: USDA-N7005, USDA-N8002 and other later releases descend from it.",
        results=["Determinate Group VII, adapted to 30-37° N"]),
    "nitraosy": dict(
        name="Nitrasoy", type="cultivar", released=2006, mg="VI", tags=["nfix", "research"], doc="article",
        headline="A soybean that cannot nodulate, on purpose.",
        story="Carrying the non-nodulating gene rj1, Nitrasoy depends on soil nitrogen. That makes it a legume crop for fields that "
              "receive animal waste, and a control for measuring how much nitrogen fixation contributes to yield.",
        firsts=["Non-nodulating cultivar released as an option for land application of animal waste"],
        results=["rj1 from PI 548192 via a Lee backcross line (D68-0099 × Cook)"]),
    "n98-4445a": dict(
        name="N98-4445A", type="germplasm", released=2002, mg="IV", tags=["fatty"], doc="article",
        headline="Mid-oleic oil, above anything in the U.S. germplasm collection.",
        story="About 55% oleic acid in the oil, with linolenic acid falling below 3% as a side effect: a source for breeding "
              "mid-oleic varieties without transgenes.",
        results=["Oleic acid ~550 g/kg, 340-380 g/kg above commercial varieties and 47 g/kg above the highest in the U.S. collection",
                 "Linolenic acid below 30 g/kg"]),
    "nc-raleigh": dict(
        name="NC-Raleigh", type="cultivar", released=2002, mg="VII", tags=["yield", "oil", "disease", "food"], doc="article",
        headline="High yield, small seed and high oil, with a long list of disease resistances.",
        story="From N85-492 × the high-oil recurrent-selection line N88-480. NC-Raleigh out-yielded Pioneer 97B61 in North Carolina "
              "trials and resists Soybean mosaic virus, stem canker, bacterial pustule and frogeye leaf spot.",
        results=["336 kg/ha more than Pioneer 97B61 (3001 kg/ha) in NC Official Variety Trials, 1999-2001"]),
    "nc-roy": dict(
        name="NC-Roy", type="cultivar", released=2001, mg="VI", tags=["yield", "disease"], doc="article",
        headline="A high-yielding Group VI alternative from Holladay × Brim.",
        story="NC-Roy became the yield check that many later Group VI releases are measured against.",
        results=["Good lodging resistance and resistance to Soybean mosaic virus"]),
    "soyola": dict(
        name="Soyola", type="cultivar", released=None, mg="VI", tags=["fatty", "yield"], doc="none",
        headline="Reduced linolenic acid in a high-yielding cultivar.",
        story="The registration article was not available here; the unit's records describe high yield with reduced linolenic acid."),
    "n7001": dict(
        name="N7001", type="cultivar", released=2000, mg="VII", exotic_pct=50, exotic="PI 416937 (Japan) 50%",
        tags=["exotic", "yield"], doc="article",
        headline="The first U.S. cultivar with the Japanese landrace PI 416937 in its pedigree.",
        story="N77-114 × PI 416937. Released for high yield and a pedigree unlike other North American cultivars, N7001 opened a "
              "lineage that runs through N7002, N8001 and USDA-N8002 to USDA-N7005.",
        firsts=["First public U.S. cultivar with PI 416937 in its pedigree"]),
    "n7102": dict(
        name="N7102", type="cultivar", released=None, mg="VII", tags=["food", "disease"], doc="none",
        headline="A Group VII cultivar for soyfoods.",
        story="The registration article was not available here; see the citation for details."),
    "n6201": dict(
        name="N6201", type="cultivar", released=None, mg="VI", exotic_pct=50, exotic="Nakasennari (Japan) 50%",
        tags=["food", "exotic", "disease"], doc="none",
        headline="Large seed for soyfoods, from a Japanese cultivar.",
        story="The registration article was not available here; see the citation for details."),
    "n7101": dict(
        name="N7101", type="cultivar", released=2000, mg="VII", tags=["food"], doc="article",
        headline="Small seed for the Japanese soyfoods export market.",
        story="Released for its potential in exports to Japan, N7101 later became a parent of the smaller-seeded N8101."),
    "n7103": dict(
        name="N7103", type="cultivar", released=None, mg="VII", tags=["yield", "food", "disease"], doc="none",
        headline="Lodging-resistant Group VII cultivar, later the adapted parent of the wild-soybean Core Set.",
        story="The registration article was not available here; see the citation for details."),
    "prolina": dict(
        name="Prolina", type="cultivar", released=1996, mg="VI", tags=["protein"], doc="article",
        headline="High seed protein, harvested from a long recurrent-selection programme.",
        story="Prolina came from the first cycle of population NRS4, made by crossing high-protein lines from cycle 7 of an older "
              "protein selection population with Bragg, Ransom and Davis.",
        results=["High-protein parents carried 470-490 g/kg seed protein"]),
    "n94-2575": dict(
        name="N94-2575", type="germplasm", released=1996, mg="VII", tags=["fatty"], doc="article",
        headline="About 4% palmitic acid: low saturated fat in a southern line.",
        story="Released with C1943 from a collaboration with Purdue, combining low-palmitate sources.",
        results=["Palmitic acid ~40 g/kg, 60-70 g/kg below cultivars; total saturates ~70 g/kg"]),
    "c1943": dict(
        name="C1943", type="germplasm", released=1996, mg="III", tags=["fatty"], doc="article",
        headline="The northern partner of N94-2575, also near 4% palmitic acid.",
        story="N79-2077-12 × C1726: two earlier low-palmitate sources combined.",
        results=["Palmitic acid ~40 g/kg"]),
    "graham": dict(
        name="Graham", type="cultivar", released=1996, mg="V", tags=["yield", "exotic"], doc="article",
        headline="A Group V cultivar for sandy coastal soils, with Midwestern genes.",
        story="N77-114 × Pixie. A quarter of Graham's pedigree is Midwestern, unusual for southern Group V cultivars at the time.",
        firsts=["Only Group V cultivar then tracing more than 10% of its pedigree to Midwestern germplasm"]),
    "clifford": dict(
        name="Clifford", type="cultivar", released=1994, mg="V", tags=["yield", "disease"], doc="article",
        headline="Productivity, lodging resistance and mosaic-virus resistance in Group V.",
        story="N77-114 × N77-179. Named for Clifford Elledge, a technician in the NC State soybean programme from 1946 to 1977."),
    "holladay": dict(
        name="Holladay", type="cultivar", released=1993, mg="V (early)", tags=["yield"], doc="article",
        headline="A productive, lodging-resistant early Group V cultivar and a prolific parent.",
        story="N77-179 × Johnston. Holladay is a parent of NC-Roy and NC-Miller."),
    "pearl": dict(
        name="Pearl", type="cultivar", released=1994, mg="VII", tags=["food"], doc="article",
        headline="Bred for natto.",
        story="A special-purpose small-seeded cultivar; seed was screened through 0.48 cm holes during development. Its Vance parent "
              "has a wild or semi-wild ancestor."),
    "brim": dict(
        name="Brim", type="cultivar", released=1990, mg="VI", tags=["yield", "disease"], doc="article",
        headline="High productivity and mosaic-virus resistance in Group VI.",
        story="Young × N73-1102 (Tracy × Ransom), advanced by single-seed descent. Brim is a parent of NC-Roy."),
    "n79-2077-12": dict(
        name="N79-2077-12", type="germplasm", released=None, mg=None, tags=["fatty"], doc="none",
        headline="An early low-palmitic source.",
        story="Later combined with C1726 to make C1943. The registration article was not available here."),
    "n87-2122-4": dict(
        name="N87-2122-4", type="germplasm", released=None, mg=None, tags=["fatty"], doc="none",
        headline="Reduced palmitic acid.", story="The registration article was not available here."),
    "n88-480": dict(
        name="N88-480", type="germplasm", released=None, mg="VII", tags=["oil", "research"], doc="none",
        headline="High seed oil from recurrent selection.",
        story="From the fourth cycle of a population selected for oil (described in the NC-Raleigh article); paternal parent of "
              "NC-Raleigh."),
    "c1726-c1727": dict(
        name="C1726 and C1727", type="germplasm", released=1990, mg=None, tags=["fatty", "research"], doc="article",
        headline="Mutants of Century with lower and higher palmitic acid.",
        story="Found among ethyl methanesulfonate-treated Century plants in a programme with Purdue: C1726 low, C1727 high.",
        results=["Palmitic acid 8.5% (C1726) and 17.2% (C1727) of the oil, against normal levels in Century"]),
    "young": dict(
        name="Young", type="cultivar", released=None, mg="VI", tags=["yield", "disease"], doc="none",
        headline="A high-yielding Group VI cultivar, and parent of Brim, N6001 and N6002.",
        story="The registration article was not available here; see the citation for details."),
    "johnston": dict(
        name="Johnston", type="cultivar", released=None, mg="VIII", tags=["yield", "disease"], doc="none",
        headline="A Group VIII cultivar, and parent of Holladay.",
        story="The registration article was not available here; see the citation for details."),
    "nc101-to-nc112": dict(
        name="NC101 to NC112", type="germplasm set", released=1986, mg="VI and VII", tags=["protein", "research"], doc="article",
        headline="Twelve lines that show what recurrent selection did to seed protein.",
        story="Paired lines from the start and the end of long recurrent selection for protein in two populations, released to "
              "study how seeds accumulate protein.",
        results=["Cycles 0 and 9 of population IA (NC101-NC106); cycles 0 and 6 of population IIA (NC107-NC112)"]),
    "ransom": dict(
        name="Ransom", type="cultivar", released=1973, mg="VII", tags=["yield"], doc="article",
        headline="A Group VII cultivar from a long Roanoke-Ogden-Lee lineage.",
        story="(N55-5931 × N55-3818) × D56-1185, tested as N64-2430. Ransom is an ancestor of Brim and many later lines."),
    "pickett-71": dict(
        name="Pickett 71", type="cultivar", released=1971, mg="VI", tags=["nematode", "disease"], doc="article",
        headline="Pickett's cyst-nematode resistance plus Phytophthora resistance.",
        story="Pickett × a Phytophthora-resistant Lee type, from a cooperative regional programme (Mississippi and Tennessee).",
        results=["Highly resistant to SCN races 1 and 3; resistant to Phytophthora rot"]),
    "dare": dict(
        name="Dare", type="cultivar", released=1965, mg="VI", tags=["yield"], doc="article",
        headline="Out-yielded Hood and Lee in the Southeast.",
        story="D52-810 × Hill, by Charles Brim. Dare is in the pedigrees of Holladay and NC-Raleigh.",
        results=["37.4 bu/A vs 34.8 for Hood over 19 comparisons, 1962-1964"]),
    "pickett": dict(
        name="Pickett", type="cultivar", released=1965, mg="VI", tags=["nematode", "exotic"], doc="article",
        headline="Cyst-nematode resistance from the Chinese landrace Peking.",
        story="NC55-1, a Lee backcross carrying Peking's resistance, crossed with a white-flowered Lee sister line and Dorman.",
        firsts=["An early cyst-nematode resistant cultivar"]),
    "jackson": dict(
        name="Jackson", type="cultivar", released=1953, mg="VII", tags=["yield"], doc="none",
        headline="An early Group VII cultivar and a founder of later southern pedigrees.",
        story="The registration article was not available here; Jackson appears in the pedigrees of Hutton, Holladay and NC-Raleigh."),
    "roanoke": dict(
        name="Roanoke", type="cultivar", released=1946, mg="VII", tags=["oil", "yield"], doc="none",
        headline="High oil for the South, at the start of the programme.",
        story="Roanoke sits in the pedigrees of Ransom, Dare, Holladay and NC-Raleigh. The registration article was not "
              "available here."),
    "black-raleigh": dict(
        name="Black-Raleigh", type="cultivar", released=None, mg="VII", tags=["yield", "oil"], doc="none",
        headline="An early release, recorded for yield and oil.", story="No registration article or GRIN record was found."),
    "satelite": dict(
        name="Satelite", type="cultivar", released=None, mg=None, tags=["fatty"], doc="none",
        headline="Low palmitic and low linolenic acid combined.",
        story="No registration article or GRIN record was found here."),
}


# Release-to-release descent within the unit's own releases, as described in the registration articles.
# (parent id, child id, via): 'via' names the intermediate breeding line(s) when the parent is not a direct parent.
LINEAGE = [
    ("roanoke", "ransom", "N55-5931"), ("roanoke", "dare", "D52-810"),
    ("jackson", "holladay", "D58-3358 > N77-179"), ("dare", "holladay", "N70-1549 > N77-179"),
    ("dare", "clifford", "N77-179"), ("ransom", "clifford", "N70-2173 > N77-114"), ("ransom", "graham", "N70-2173 > N77-114"),
    ("ransom", "brim", "N73-1102"), ("ransom", "prolina", "population NRS4"), ("pickett", "pickett-71", ""),
    ("young", "brim", ""), ("johnston", "holladay", ""), ("holladay", "nc-roy", ""), ("brim", "nc-roy", ""),
    ("holladay", "nc-miller", ""), ("n88-480", "nc-raleigh", ""), ("johnston", "nc-raleigh", "N85-492"),
    ("c1726-c1727", "c1943", ""), ("n79-2077-12", "c1943", ""), ("c1726-c1727", "n94-2575", "N90-2013 selection"),
    ("n79-2077-12", "n94-2575", "N90-2013"), ("pearl", "nc114-and-nc115", ""), ("nc114-and-nc115", "n8101", ""),
    ("n7101", "n8101", ""), ("n7001", "n7002", ""), ("n7001", "n8001", ""), ("n7002", "n8002", ""),
    ("n7002", "usda-n7005", ""), ("n6202", "n6002", ""), ("young", "n6001", ""), ("young", "n6002", ""),
    ("nc-roy", "usda-n6003lp", ""), ("nc-roy", "usda-n6004", ""), ("n7103", "usda-mxs-cs1-1-to-usda-mxs-cs1-17", ""),
]
