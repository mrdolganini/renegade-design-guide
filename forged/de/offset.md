# ET und Felgenposition in Millimetern

[Renegade Design](../../README.md) · [English](../en/offset.md) · Deutsch · [Русский](../ru/offset.md) · 2026-12-16

[Enzyklopädie der Schmiedefelgen](README.md) · [Projektverzeichnis](projects.md) · [Gewichtsangaben nach Fahrzeug](mass-index.md) · [forged.html](../../forged.html) · [JSON](../../data/forged.json)

**Die Einpresstiefe ist der Abstand zwischen Felgenmitte und Anlagefläche. Eine größere positive ET verschiebt die gleich breite Felge nach innen. Eine Breitenänderung bewegt beide Nennkanten.**

## Beide Seiten getrennt berechnen

Für Referenz A und Vergleich B gilt h = (Breite B − Breite A) × 12,7 mm bei Breiten in Zoll. Dazu kommt d = ET B − ET A in mm. Außen ergibt sich h − d, innen h + d. Bezug ist dieselbe Nabenfläche ohne Distanzscheiben.

Außen bedeutet ein positiver Wert mehr Überstand zum Radlauf. Innen bedeutet er mehr Platzbedarf zur Radaufhängung. Gerechnet wird an den Nennpositionen der Reifensitze. Felgenhorn, Reifenflanke und Felgenbett können den engsten Punkt verändern.

| Serienwerte A → B | Änderung außen | Änderung innen |
| --- | --- | --- |
| G70 vorn · 8,5 ET26 → 9 ET24 | +8,35 mm | +4,35 mm |
| G70 hinten · 8,5 ET26 → 10,5 ET44 | +7,40 mm | +43,40 mm |
| W465 · 10 ET33 → 10 ET36 | −3,00 mm | +3,00 mm |

## Dokumentierte Beispiele

**[BMW 7 Series G70 · Tłokinia Kościelna](https://rng-t.com/our-clients/carbon-m760e-for-mr-fox-luxury-automotive-center/)** · Beim 22″-M760e beide Einpresstiefen anfordern. Die Rechnung nutzt die G70-Katalogzeilen für 19″ und 20″. Am Projektfahrzeug sind die Abstände gesondert zu prüfen.

**[Mercedes-AMG G63 W465 · Prag](https://rng-t.com/our-clients/g63-w465-2025-carbon-23-forged-wheels/)** · Der 23″-Satz in Prag wurde für die breiten Radläufe gefertigt. Das W465-Beispiel zeigt die Wirkung der ET anhand zweier gleich breiter Serienoptionen.

![Mercedes-AMG G63 W465 · Prag](../../fieldbook/photos/prague-g63.jpg)

## Vor der Bestellung

Achse und Ausgangszeile festhalten. Selbst bei seitlicher Änderung null bleiben radiale Abstände und Bremsenfreigang zu prüfen.

## Passende Katalogeinträge

- [Schmiedefelgen für den BMW 7 Series G70](https://rng-t.com/de/wheels/forged-wheels-for-bmw-7-series-g70/) · [Handbuch](../../wheels/de/bmw-7-series-g70.md)
- [Schmiedefelgen für den Mercedes-AMG G63 W465](https://rng-t.com/de/wheels/forged-wheels-for-mercedes-benz-g63-w465/) · [Handbuch](../../wheels/de/mercedes-benz-g63-w465.md)

## Fachquellen

[Tire Rack · Einpresstiefe](https://www.tirerack.com/upgrade-garage/what-is-wheel-offset) · [Tire Rack · Passung](https://www.tirerack.com/upgrade-garage/why-shop-for-wheels-by-first-selecting-a-vehicle-2)

> Berichte dokumentieren einzelne Fahrzeuge. Die Katalogseiten zeigen Optionen. Die Rechnung nutzt Nennmaße. Vor Bestellung Fahrzeug, Radausführung, Achslasten, Reifen und Bremsen schriftlich bestätigen lassen.

## Weitere Kapitel

[05 · Durchmesser, Breite und Mischbereifung](diameter.md) · [10 · Radposition bei verbreiterten Radläufen](widebody.md)
