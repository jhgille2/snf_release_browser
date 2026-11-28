# Raleigh Soybean Releases

An interactive gallery of the soybean cultivars and germplasm released by the USDA-ARS Soybean Nitrogen Fixation unit in Raleigh, North Carolina, from Roanoke (1946) to USDA-N6006 (2023). The site has five parts:

- **Gallery.** An exhibit for every release, grouped into four eras ("rooms"). Each exhibit shows what the release was bred for, its firsts and its trial results, the exotic share of its pedigree, its colours and seed traits, links to its GRIN-Global records and to the SoySNP50K Pedigree Explorer, and its registration article.
- **Lineage hall.** Which releases descend from earlier releases, as described in the registration articles.
- **Trends.** Breeding goals by era, the rise of exotic germplasm, maturity group, seed size, protein against oil, and the shift from cultivars to germplasm.
- **Story.** Eight chapters of commentary on the programme's threads. The same text is in [`wiki/`](wiki/) for the repository wiki.
- **About the data.** Sources and caveats.

Live site: https://jhgille2.github.io/snf_release_browser/

## Data

Only public sources and the releases' own registration documents are used:

- **Registration articles** (*Crop Science*, *Journal of Plant Registrations*, *Agronomy Journal*). Exhibit text, firsts, trial results, exotic shares and lineage are paraphrased from them. No article text is redistributed; each exhibit links to its article.
- **USDA GRIN-Global.** Accession records, pedigrees and evaluation observations: colours, maturity group, seed protein, oil, weight and fatty acids.
- **SoySNP50K and the [SoySNP50K Pedigree Explorer](https://github.com/jhgille2/soybase_grin_pedigree_explorer).** Releases that were genotyped link to their marker-checked pedigrees.

Thirteen exhibits are brief because their registration article was not available when the site was built. Adding the PDFs and rebuilding will fill them in.

## Building

The build scripts read a local roster of releases and the registration PDFs from a Zotero collection. The PDF text stays in a private working folder outside this repository.

| Script | Does |
|---|---|
| `build/01_roster_and_pdfs.py` | matches each release on the roster to its registration PDF in Zotero and extracts the text (private) |
| `build/02_public_data.py` | fetches GRIN-Global records for every release and notes SoySNP50K and Pedigree Explorer membership |
| `build/curated.py` | exhibit text written from the articles, era definitions, breeding goals and release lineage |
| `build/03_build_site_data.py` | merges everything into `data/releases.json` |
| `build/04_story.py` | writes `data/story.json` and the `wiki/` pages, with numbers computed from the data |
| `build/page.html`, `build/05_export.py` | the page source, and the export that writes `index.html` for GitHub Pages |

The site is static: `index.html` plus `data/*.json`.

## License

Code: MIT (see [LICENSE](LICENSE)). The exhibit text is original commentary on the cited registration articles; cite the articles themselves for the underlying results.
