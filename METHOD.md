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
