# Warum leuchtet beim Audi R8 die Airbaglampe weiter, obwohl die ESC-Leuchte aus ist?

[RNG Research](https://rng-t.com/de/research/audi-r8-esc-airbag-warning-b13bcf2/?utm_source=github&utm_medium=referral&utm_campaign=research221)

Erst leuchteten beide Kontrolllampen. Beim nächsten Einschalten der Zündung blieb nur die Airbagleuchte an. Beim Audi R8 4S für die USA, Modelljahr 2017, sollten Sie beide Systeme zeitnah auslesen lassen. Eine ABS-Leuchte allein reicht für diese Zuordnung nicht aus.

Warum die Warnungen unterschiedlich lange bleiben

Erkennt das ABS/ESC-Steuergerät J104 einen relevanten Fehler, schaltet es die Multikollisionsbremse ab. Das Airbagsteuergerät J234 speichert B13BCF2. Tritt ein sporadischer Fehler nicht erneut auf, kann die ESC-Leuchte beim nächsten Einschalten der Zündung erlöschen. Solange der Eintrag in J234 steht, bleibt die Multikollisionsbremse deaktiviert. Ob die Airbags selbst auslösen würden, lässt sich daraus nicht ableiten.

Was die Werkstatt vor dem Löschen braucht

Halten Sie sicher an, beachten Sie die Hinweise im Fahrzeug und kontaktieren Sie die Pannenhilfe. Notieren Sie die Reihenfolge der Meldungen. Löschen Sie keine Einträge und schalten Sie die Zündung nicht wiederholt ein und aus. Nach 40 Zündzyklen ohne erneutes Auftreten kann der ursprüngliche ABS-Eintrag verschwinden.

Bitten Sie um ein vollständiges ODIS-Protokoll mit Geführter Fehlersuche. Die Werkstatt behebt zuerst eine festgestellte Ursache. Für den Fall, dass kein erklärender Eintrag mehr vorliegt, beschreibt Audi ebenfalls das Löschen von B13BCF2. Anschließend prüft die Werkstatt bei einer Probefahrt, ob Fehler zurückkehren. Bei erneuter Warnung sofort wieder auslesen lassen. Ein Austausch von J234 behebt dieses konkrete Problem nicht.

Lassen Sie vor dem Löschen die Fehlerspeicher beider Steuergeräte dokumentieren. Adresse 0003 steht für ABS/ESC (J104), 0015 für das Airbagsteuergerät (J234). Melden Sie es gesondert, wenn nur die ABS-Leuchte brennt.

Audi-Unterlagen für die USA

Audi · 2056406/5 · 1–2

Audi ATU · 22–24

---

- <https://static.nhtsa.gov/odi/tsbs/2024/MC-11002933-0001.pdf>
- <https://static.nhtsa.gov/odi/tsbs/2016/SB-10106088-2280.pdf>

## Weitere Beiträge

- [Beim Start meines TT von 2019 leuchten mehrere Lampen auf. Reicht ein Foto der ABS-Warnung?](audi-tt-2019-warning-lights-j500.md)
- [Bei meinem Audi leuchten ABS und ESC. Muss gleich ein neuer Sensor her?](audi-abs-esc-wheel-speed-signal.md)
