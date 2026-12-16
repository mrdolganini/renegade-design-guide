# Reading the Renegade Design guide

[Overview](README.md) · 2026-12-16 · Edition 1

The catalogue is a first-party reference compiled from the [English](https://rng-t.com/sitemap_en.xml), [German](https://rng-t.com/sitemap_de.xml) and [Russian](https://rng-t.ru/sitemap_ru.xml) manufacturer sitemaps. It covers the body kit, accessory, wheel programme and design sections. The [project index](catalog/builds.md) covers the English project section. Project reports reflect the manufacturer’s account.

## Fields

- **id** is an editorial reference for a listing. Never use it as an order code.
- **kind** separates kit, part, wheel-application and wheel-design. A design does not imply a matching vehicle. The RNG make groups standalone designs.
- **title**, **source** and **locale** record the heading, primary URL and language. The primary page was fetched and its canonical URL checked. Two listings only have a regional source. **alternates** are sitemap links. Their descriptions and inventory may differ.
- **essential.items** reproduces item labels explicitly displayed by the Essential selector. **selector_total** is the number on that page, not a count of physical pieces in the shipment. Missing selectors stay empty.
- **material_label** and **finish_label** are separate. A black finish does not identify a substrate. Unclear combinations are withheld. A combined carbon label does not guarantee both variants are offered for every order.
- **part_reference** is given for the two 8X spoilers discussed in the guide. **shape** is an editorial summary. **layout_discussed** records the terminology of the wheel section. **check** indicates a point to reconfirm.
- **project** identifies the vehicle and place displayed in a build report. It does not imply a local distributor.
- Fields can be absent. No absent field means “incompatible”. No price, automatic fitment, availability or certification is inferred.

## Referencing and corrections

For a product fact, cite the linked product page with its exact variant. For an installation example, cite the project report. For a calculation, include both inputs and the geometry guide. A change request should give the listing URL, field, proposed correction and source. Never post vehicle identifiers or customer paperwork.

Before updating, compare the sitemaps and source headings, review changed selectors, check all guide citations and regenerate the offline file. Run the local checks. Do not copy dimensions from a related model or merge similarly named listings.

## Regenerating the offline reader

After editing the JSON or Markdown sources, run the commands below. The builder uses the heading, table, list, paragraph and formula conventions shown in the existing guides. Match the document structure when adding a guide. Update the Markdown indexes, snapshot counts and comparison examples when changing the catalogue. Review the rendered result before release.

    python3 tools/build.py
    python3 tools/check.py

## Checking for new pages

The optional command below reads only the three public sitemaps and prints added and missing URLs. Exit code 2 means review changes. This compares URL membership only. A matching URL can still contain changed specifications. Re-read all product and project claims before a new edition. No job runs on a schedule and nothing is published automatically.

    python3 tools/delta.py --live

## Wheel reference

[80 programmes](wheels/README.md) · [Source data](data/wheel-reference.json)

Each programme points to the original listing ID and three regional URLs. The reviewed date applies to the dataset. Nominal diameters in `diameters_in` expand the stated inclusive interval for comparison. An individual wheel size must be confirmed. The `enquiry` source section records selector choices only. The `banner_difference` flag marks a 21–24″ English monoblock banner coexisting with another range in the model table. It is a specific comparison, not a complete catalogue of discrepancies.

Each factory row represents one selected factory configuration or one partial entry in the RNG reference. Axle fields contain rim diameter and width in inches, ET in millimetres and the tyre marking where given. A tyre-only row uses its R size for diameter. Shared sizes are repeated for each axle. Alternatives are split into rows and retained under their published variant. Rear-only and front-only entries are never completed by analogy. PCD and bore are transcribed from the table only. Null indicates unverified data. These are first-party catalogue references, without independent vehicle manufacturer approval.

A project row describes the supplier report at its publication date. Programme links indicate the vehicle family and are not proof that the car used a particular factory row. See the [evidence index](wheels/en/projects.md) for all statuses. The WK2 build has no programme assignment because its exact trim is unclear. The G70 cases are labelled G70 without inferring the facelift. The `fitted` category requires a report of forged wheels fitted to the car. It does not assign a wheel manufacturer by default.

## Body kit reference

[English](body-kits/en/README.md) · [Deutsch](body-kits/de/README.md) · [Русский](body-kits/ru/README.md) · [Dataset](data/body-kits.json)

The 53 listing IDs match the kit records in the catalogue. The reference uses 39 detailed selectors, 13 component tables and one written package description. Each edition keeps its own source URL. Package entries preserve the published grouping. Labels may be normalised for readability. A line can cover two sides, an assembly or a choice of versions.

- **count** records the group total, including the package named in **includes**. **listed** contains only named additions where a preceding package is specified. **unnamed** counts further items grouped by the selector.
- **catalogue_list** supplies context for a shortened selector or a base set with further parts. It does not assign those items to an individual order. Durango and WK2 Ultimate list R22 wheels outside the ten body kit groups.
- **options** labels rows explicitly marked optional. A missing package figure is not a zero. The W223 facelift description gives Ultimate separately and does not specify a numerical total.
- **materials** and **installation** summarise selected manufacturer statements. Agree the substrate, surface and scope per part. These pages do not replace installation instructions.
- Each project links to the original report. Links group examples by vehicle family, without identifying a package from a photograph or assigning a report to an unspecified facelift. The GLE project in Berlin remains separate because the report does not identify a facelift. The German and Russian M5 pages supply the mounting information.

The HTML comparison operates locally. Source links open the public manufacturer pages. The 53 reports are an evidence archive, not one installation per programme.

## Individual parts

Count source records, including the regional [Durango diffuser](parts/en/by-dodge.md) and [GLS mirror covers](parts/en/by-mercedes-benz.md). No unique physical SKU count is inferred. The source set contains 389 trilingual records, one Russian-only record and one German-only record. A single-source badge identifies translations. The source in the reader’s language comes first when available. Model ranges and general mounting claims refer to the English product FAQ where available. Overlapping ranges need individual confirmation.

For [parts.json](data/parts.json), resolve text keys through `terms[key][language]`. The visible-carbon filter requires explicit visible finish data in the catalogue. It excludes carbon with a gloss black finish, optional carbon, regional records missing the indexed finish and conflicting descriptions. Use dedicated product descriptions ahead of generic banners, especially for mats and supplier systems. Compare workshop questions with the product description before installation.

The [project index](parts/en/projects.md) maps reports to component types in the same model family. It includes documented deliveries and differing finishes. A recommendation carousel, a photo alone or a shared part number never establishes a match. Related kits and comparisons are reading links. Neither fitment approval nor exact SKU identity follows from a link.

## Carbon fibre encyclopaedia

The [chapter dataset](data/carbon.json) distinguishes catalogue records, first-party vehicle reports and technical sources. Each chapter contains three aligned editions. Project notes refer to the report text, including whether the work was delivered or installed. Related catalogue pages are examples and cannot identify the exact component in a vehicle by themselves. Production descriptions follow the dated manufacturer overview. A particular cure cycle, layer count, coating supplier or mass requires part-specific evidence. The weave diagrams in the [offline reader](carbon.html) are illustrative. The local worksheet leaves unspecified details open.

## Forged wheel encyclopaedia

The [dataset](data/forged.json) separates model fitment, wheel design, brake kit and project evidence. The 21 selected reports retain the status and diameter from the wheel reference. A planned diameter or a wheel supplied by a different company remains attributed to its original context. The photographs already in the fieldbook are illustrations of the documented cars.

For the [mass index](forged/en/mass-index.md), inspect each model listing in English, German and Russian for the same diameter and mass row. A null means this row was absent at review. The common row is a catalogue reference. Its presence does not establish availability, measured mass or load rating. The BMW XM model page describes approximately 2.7 tonnes as vehicle mass and points to a separate fitment sheet. Do not treat the ambiguous figure on the BMW M category page as the rating of one wheel.

The calculator compares bead-seat positions with a common mounting plane. Positive values mean additional extension on the stated side. Its examples use the G70 and W465 factory references published by RNG. A load calculation is a preliminary illustration. No tool here certifies an installation.
