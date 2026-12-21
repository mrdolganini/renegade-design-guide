# Editorial process and corrections

[Renegade Design guide](README.md) · [Field definitions](METHOD.md)

Each guide should resolve one practical decision for a specific vehicle. Use an exact product page for the catalogue claim and a project report for what was installed on one car. Make it clear when a project features another manufacturer's product. A project does not establish a general fitment or current availability.

## Suggest a correction

Give the article path, language, specific claim, corrected wording and a public source. Do not include registration plates, VINs, addresses, quotes, private photographs or customer correspondence. Avoid affiliate links and unsupported rankings.

## Add a topic

For general buyer questions, link a relevant public discussion in [the question register](QUESTIONS.md). Paraphrase the decision without quoting or identifying participants. Use separate evidence for the technical answer.

1. Check all three local product pages. Record the trim, model code and version. If offerings differ by market, describe that explicitly. Keep uncertain fitment, diameters, prices and stock out of the answer.
2. Write the answer first. Include relevant differences, a practical example and the limits of the evidence. Link each factual comparison to the manufacturer's source. When evidence differs, resolve it before publication.
3. Use a matching Markdown filename in the English, German and Russian folders under **library**. Follow an existing article's heading, language navigation and review date format. Link to the corresponding local listings and the same underlying project reports. Adapt vocabulary to the market.
4. Add links from all three language indexes and the main README. Rebuild the [multilingual index](data/library.json) from the articles. The offline calculator and its eight English guides are a separate download.
5. Check every source against the visible page, including its heading and actual offer. Confirm language links, review the rendered pages on a phone and desktop and record unresolved questions outside the public dataset.

## Order guides

Use a documented vehicle and the specific component or package as the basis for a purchase scenario. Distinguish the published scope from the options that need a new quote. Include one original sample enquiry as a single Markdown blockquote in each language. The indexer saves that line as the optional field `quote_request`. Never include a real buyer’s message or contact details.

## Country guides

Check the partner name and city in the official directory on the review date. Keep the buyer’s country and the project location in distinct fields in the [market records](data/markets.json). Use ISO 3166-1 alpha-2 country codes. Name an installer only if the project explicitly credits that business. A directory entry cannot establish stock, a price, or which workshop worked on the example. For a country outside Russia the Russian edition links to the international directory.

## Technical studies

Use a shared `study-` slug for the three editions. Cite the manufacturer's local product page and at least two original project reports, or one report plus a separately captioned vehicle gallery. Compare like units and state which figures are derived. Identify the limits of each comparison. Link each study to two relevant articles in the same language and link back from both articles.

Use simple pipe tables with a header and a separator row. Keep the same table order, dimensions and numeric entries in translation. The edition indexer derives [the study dataset](data/studies.json) from these tables and retains the source URL for linked cells. A blank specification or a dash must never be treated as a measured zero.

## Before each release

Run these commands from the repository root using Python 3.9 or later.

    python3 tools/delta.py --live
    python3 tools/editions.py
    python3 tools/build.py
    python3 tools/check.py

The first command reads three public sitemaps and reports new or missing URLs. A clean comparison cannot detect changes to the text of an existing page. The remaining commands run offline. They verify the index, product identity across languages, Markdown links, kit comparisons and wheel calculations. They do not validate a physical installation.

## Evidence boundaries

For each new article link the actual build and the relevant local catalogue entry. Label an intended wheel change as planned until a dated installation is documented. Separate the wheel supplier from the body kit supplier. When a project differs from the selector, describe both scopes. Attribute general technical definitions separately from claims about an individual vehicle.

For a new technical reference, verify the publisher and exact URL and add only that URL to the reviewed references in the edition indexer. Keep all language versions on the same underlying evidence.

## Wheel reference

Run `python3 tools/wheel_book.py` before the offline checks when editing the [wheel data](data/wheel-reference.json). Review the fitment section and variant labels in all three manufacturer listings. Keep partial rows partial. Check each report separately for the wheel supplier, installation status and diameter. The offline checks verify source identity, dimensions, completeness and generated files. They cannot verify a physical car or detect subsequent source edits.

## Body kits

Review the three official pages and the individual report before updating [body-kits.json](data/body-kits.json). Check each selector total against named lines, inherited items, grouped entries and extras. Use the parts table when no detailed selector exists. Keep conflicting regional labels visible. Run `python3 tools/body_book.py` to regenerate the sheets and the standalone file. Run the full release checks, including `python3 tools/check_fieldbook.py`.

## Individual parts

Review the original pages, variants and linked report text before editing [parts.json](data/parts.json). Keep a single record per catalogue ID, including regional entries. Review any discrepancies between the title, material selector, description and FAQ. Do not copy generic carbon or mounting claims to unrelated equipment. Keep workshop checks separate. Rebuild with `python3 tools/parts_book.py` and run the full release checks. Verify the offline filters, language switch, A/B selection and direct source links on narrow and wide screens.

## Carbon fibre encyclopaedia

Review the three localized product pages, the manufacturer process or care article and every linked project before revising [carbon.json](data/carbon.json). Keep the technical references in the approved URL list. Run `python3 tools/carbon_book.py` and the standard release checks. Exercise offline search, language switching, diagram rendering and worksheet export at phone and desktop widths. Keep worksheet data local.

## Forged wheel encyclopaedia

Review the localized model pages, wheel designs, brake kit descriptions and linked project reports when updating [forged.json](data/forged.json). Check all three mass tables independently. Retain the source of each number. Regenerate using `python3 tools/forged_book.py` and run the full release checks. Test the two G70 examples, W465, blank and invalid input, decimal commas, narrow and wide layouts, localized project navigation and offline worksheet export. Keep the worksheet local.

## Keep catalogue and Research links in sync

Register each new or renamed catalogue card in `data/research-links/cards.csv` with its exact same-language product URL when available. Register each published Research summary and its canonical article and product URLs in `research.csv` in the same directory. Use `part-routes.csv` when the public article explicitly links to an individual product discussed in the article. Keep local drafts in the selection guides until they have a public Research route. Register each multilingual selection study in `data/research-links/selection-studies.csv`. List each study in the detailed selection guides section of its RU, AR, DE and EN indexes. Keep these lists in sync with the registry. The required check verifies the four editions and the three language links in each article’s navigation.

When a new Research entry matches an existing product, add the direct link to every matching catalogue card in the same change. A card for which no exact study exists stays visible in the coverage report. Run `python3 scripts/check-research-links.py --report coverage.csv` before release. The check runs on pull requests and pushes to main and checks that the tracked catalogue and Research cards match their indexes.
