#!/usr/bin/env python3
"""Check catalogue Research links and localized selection studies."""
import argparse
from collections import Counter, defaultdict
import csv
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "data/research-links"
GROUPS = ("body-kits", "wheels", "parts")
RESEARCH_PREFIX = {
    "ru": "https://rng-t.ru/research/",
    "ar": "https://rng-t.com/ar/research/",
    "de": "https://rng-t.com/de/research/",
    "en": "https://rng-t.com/research/",
}
LANGUAGES = tuple(RESEARCH_PREFIX)
SELECTION_SECTIONS = ("wheel-selection", "part-selection")
SELECTION_SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
SELECTION_INDEX_HEADINGS = {
    "ru": "Подробные руководства по подбору",
    "ar": "أدلة الاختيار المفصّلة",
    "de": "Vertiefende Auswahlhilfen",
    "en": "Detailed selection guides",
}
SELECTION_INDEX_ENTRY = re.compile(rf"- \[.+\]\(({SELECTION_SLUG.pattern})\.md\)")
LANGUAGE_LABELS = {label: label for label in map(str.upper, LANGUAGES)}
LANGUAGE_LABELS.update({"Русский": "RU", "العربية": "AR", "Deutsch": "DE", "English": "EN"})
LANGUAGE_CODES = "|".join(re.escape(label) for label in LANGUAGE_LABELS)
SELECTION_LANGUAGE_LINK = re.compile(rf"\[({LANGUAGE_CODES})\]\(([^()\s]+)\)")
INDEX_NAMES = {"README.md", "projects.md", "materials.md"}
LINK = re.compile(r"\]\((https://[^\s)]+)\)")
RESEARCH = re.compile(r"https://rng-t\.(?:ru|com)/(?:(?:de|ar)/)?research/")
HEADINGS = {
    "ru": "Исследования по этой позиции",
    "ar": "أبحاث متعلقة بهذا المنتج",
    "en": "Research for this product",
    "de": "Research zu diesem Produkt",
}


def read_csv(name):
    with (CONFIG / name).open(encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def check_selection_indexes(registered, errors):
    """Match the detailed guides list in every localized index to the registry."""
    checked_indexes = 0
    checked_links = 0
    for section in SELECTION_SECTIONS:
        wanted = {slug for group, slug in registered if group == section}
        for language in LANGUAGES:
            path = Path("knowledge") / section / language / "README.md"
            file = ROOT / path
            if not file.is_file():
                errors.append(f"Missing selection study index: {path}")
                continue

            heading = f"\n## {SELECTION_INDEX_HEADINGS[language]}\n\n"
            _, separator, content = file.read_text(encoding="utf-8").partition(heading)
            if not separator:
                errors.append(f"Missing detailed selection guide list: {path}")
                continue

            checked_indexes += 1
            entries, _, _ = content.partition("\n\n")
            listed = Counter()
            for entry in entries.splitlines():
                match = SELECTION_INDEX_ENTRY.fullmatch(entry)
                if not match:
                    errors.append(f"Invalid selection study index entry: {path} → {entry}")
                    continue
                listed[match[1]] += 1

            for slug in sorted(listed.keys() - wanted):
                errors.append(f"Unregistered selection study in index: {path} → {slug}.md")
            for slug in sorted(wanted - listed.keys()):
                errors.append(f"Registered selection study missing from index: {path} → {slug}.md")
            for slug, count in sorted(listed.items()):
                if count > 1:
                    errors.append(f"Duplicate selection study in index: {path} → {slug}.md")
            checked_links += len(wanted & listed.keys())

    print(f"Selection study indexes checked: {checked_indexes}")
    print(f"Selection study index links checked: {checked_links}")


def check_selection_studies(errors):
    """Check every registered language edition and its reciprocal navigation."""
    studies = read_csv("selection-studies.csv")
    if not studies:
        errors.append("No registered selection studies")

    seen = set()
    checked_articles = 0
    checked_links = 0
    for study in studies:
        section, slug = study["section"], study["slug"]
        if section not in SELECTION_SECTIONS or not SELECTION_SLUG.fullmatch(slug):
            errors.append(f"Invalid selection study: {section}/{slug}")
            continue
        if (section, slug) in seen:
            errors.append(f"Duplicate selection study: {section}/{slug}")
            continue
        seen.add((section, slug))

        for language in LANGUAGES:
            path = Path("knowledge") / section / language / f"{slug}.md"
            file = ROOT / path
            if not file.is_file():
                errors.append(f"Missing selection study edition: {path}")
                continue

            checked_articles += 1
            _, _, content = file.read_text(encoding="utf-8").partition("\n\n")
            navigation, _, _ = content.partition("\n\n")
            expected = Counter(
                (other.upper(), f"../{other}/{slug}.md")
                for other in LANGUAGES if other != language
            )
            # Language switches are standalone links in the navigation paragraph.
            actual = Counter(
                (LANGUAGE_LABELS[match[1]], match[2])
                for item in navigation.split(" · ")
                if (match := SELECTION_LANGUAGE_LINK.fullmatch(item.strip()))
            )
            for label, target in sorted(expected - actual):
                errors.append(f"Missing selection study language link: {path} → [{label}]({target})")
            for label, target in sorted(actual - expected):
                errors.append(f"Unexpected selection study language link: {path} → [{label}]({target})")
            checked_links += sum((actual & expected).values())

    check_selection_indexes(seen, errors)
    print(f"Selection study articles checked: {checked_articles}")
    print(f"Selection study language links checked: {checked_links}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", type=Path, help="write the per-card coverage CSV")
    args = parser.parse_args()
    errors = []
    cards = read_csv("cards.csv")
    registered = {row["path"] for row in cards}
    discovered = {
        file.relative_to(ROOT).as_posix()
        for group in GROUPS
        for language in LANGUAGES
        for file in (ROOT / group / language).glob("*.md")
        if file.name not in INDEX_NAMES and not file.name.startswith("by-")
    }
    errors.extend(f"Card has no index entry: {path}" for path in sorted(discovered - registered))
    errors.extend(f"Stale card entry: {path}" for path in sorted(registered - discovered))
    if len(registered) != len(cards):
        errors.append("Duplicate paths in cards.csv")

    studies = read_csv("research.csv")
    index = {(row["research_id"], row["language"]): row for row in studies}
    if len(index) != len(studies):
        errors.append("Duplicate study/locale in research.csv")
    research_root = ROOT / "knowledge/research"
    study_paths = {f"{language}/{study}.md" for study, language in index}
    published_cards = {
        file.relative_to(research_root).as_posix()
        for language in LANGUAGES
        for file in (research_root / language).glob("*.md")
        if file.name != "README.md"
    }
    errors.extend(f"Study has no index entry: {path}" for path in sorted(published_cards - study_paths))
    errors.extend(f"Stale study entry: {path}" for path in sorted(study_paths - published_cards))
    expected = defaultdict(dict)
    for (study, language), row in index.items():
        canonical_prefix = RESEARCH_PREFIX.get(language)
        url = row["research_url"]
        if not canonical_prefix or not url.startswith(canonical_prefix) or "?" in url or "#" in url:
            errors.append(f"Invalid Research locale or canonical URL: {study}/{language}")
        summary = research_root / language / f"{study}.md"
        if summary.is_file() and url not in LINK.findall(summary.read_text(encoding="utf-8")):
            errors.append(f"Research summary lacks its canonical link: {study}/{language}")
        for field in ("product_url", "secondary_url"):
            if row[field]:
                expected[language, row[field]][url] = row["title"]
    part_products = {(row["language"], row["catalogue"]) for row in cards if row["group"] == "parts" and row["catalogue"]}
    for row in read_csv("part-routes.csv"):
        key = (row["research_id"], row["language"])
        source = index.get(key)
        if (
            not source or source["research_url"] != row["research_url"]
            or (row["language"], row["product_url"]) not in part_products
            or row["evidence"] != "editorial_product_link"
        ):
            errors.append(f"Unverified part route: {key}")
            continue
        expected[row["language"], row["product_url"]][source["research_url"]] = source["title"]

    report = []
    for row in cards:
        path, product, language = (row[k] for k in ("path", "catalogue", "language"))
        if path not in discovered:
            continue
        if not path.startswith(f'{row["group"]}/{language}/'):
            errors.append(f"Card group or locale mismatch: {path}")
            continue
        hrefs = set(LINK.findall((ROOT / path).read_text(encoding="utf-8")))
        if product and product not in hrefs:
            errors.append(f"Exact product link missing: {path} → {product}")
        wanted = set(expected.get((language, product), {}))
        actual = {url for url in hrefs if RESEARCH.match(url)}
        errors.extend(f"Missing Research link: {path} → {url}" for url in sorted(wanted - actual))
        errors.extend(f"Unregistered or unrelated Research link: {path} → {url}" for url in sorted(actual - wanted))
        status = "linked" if wanted and wanted == actual else "link_error" if wanted or actual else "no_exact_research" if product else "no_same_locale_product"
        report.append(row | {"research_status": status, "research_urls": " | ".join(sorted(wanted))})

    if args.report and report:
        with args.report.open("w", encoding="utf-8-sig", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=list(report[0]))
            writer.writeheader()
            writer.writerows(report)
    for status, count in sorted(Counter(row["research_status"] for row in report).items()):
        print(f"{status}: {count}")
    check_selection_studies(errors)
    for error in errors:
        print(error, file=sys.stderr)
    return int(bool(errors))


if __name__ == "__main__":
    sys.exit(main())
