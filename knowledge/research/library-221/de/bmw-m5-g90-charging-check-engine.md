# Nach dem Anschließen des Ladekabels leuchtet die Motorkontrollleuchte meines BMW M5 G90. Wie sehe ich, ob Strom geflossen ist?

[RNG Research](https://rng-t.com/de/research/bmw-m5-g90-charging-check-engine/?utm_source=github&utm_medium=referral&utm_campaign=research221)

Nach dem Anschließen leuchtet die Motorkontrollleuchte. Prüfen Sie zuerst, ob Energie übertragen wurde. Bei der Plug-in-Hybrid-Limousine M5 G90 kann das AC-Laden laut BMW trotz der Anzeige normal funktionieren. Die US-Einträge betreffen die Modelljahre 2025 und 2026. Ausstattung und Softwarestand sind entscheidend.

Wie lässt sich der Verlauf prüfen?

Wählen Sie in der US-App My BMW unter Vehicle → Charging → Charging history einen abgeschlossenen Vorgang. Vergleichen Sie Anschlusszeitpunkt, geladene Energie und Ladedauer mit dem Säulenprotokoll. Bei unvollständigen Fahrzeugdaten kann der Eintrag fehlen. Notieren Sie Ladeziel, erreichten Ladestand, Zeitpunkt und Meldungen beider Anzeigen.

Was steht im Fehlerspeicher?

Bei normalem Ladeverlauf betrifft 031BFC die Diagnose der Kondensatorentladung in der Ladeeinheit. Zu BA0023 kann BA0008 hinzukommen. Die Bulletins 61 19 25 und 61 22 25 nennen die CCU-03 mit 7,4 oder 11 kW und Integrationsstände von 24-07-500 bis 25-11-5xx. Vor einem Update prüft die Werkstatt den Softwarestand. Der Sonderfall 0318E2 in 61 23 25 betrifft eine CCU-03 mit 7,4 kW und ein 120-Volt-Ladegerät eines Drittanbieters in den USA (Level 1). Das lässt sich nicht auf andere Netze übertragen.

Was tun bei einem echten Abbruch?

Die drei Dokumente erklären diesen Abbruch nicht. Das Fahrzeug kann nach einer ungeplanten Unterbrechung selbst einen neuen Versuch starten. Laut BMW USA lässt sich dieser Vorgang über die App nicht erzwingen. Beachten Sie die Fahrzeugmeldung. Bei Wiederholung sollte die Werkstatt vor einem Teiletausch das Säulenprotokoll mit dem CCU-Speicher abgleichen.

Bei 0318E2 fotografieren Sie das Typenschild des Ladegeräts. Im beschriebenen Fall war das Fahrzeug auf 12 A begrenzt, das Ladegerät ließ 16 A zu. Verändern Sie den Strom nicht zu Testzwecken.

Quellen

BMW USA · 61 19 25 · rev. 2

BMW USA · 61 22 25 · rev. 1

BMW USA · 61 23 25 · rev. 1

My BMW USA · Charging history

My BMW USA · Charging interruption

My BMW USA · Missing data

---

- <https://static.nhtsa.gov/odi/tsbs/2026/MC-11030053-0001.pdf>
- <https://static.nhtsa.gov/odi/tsbs/2026/MC-11030052-0001.pdf>
- <https://static.nhtsa.gov/odi/tsbs/2026/MC-11030051-0001.pdf>
- <https://faq.bmwusa.com/s/article/My-BMW-App-Charging-Charging-history-Information-on-charging-processes-Jp6TX>
- <https://faq.bmwusa.com/s/article/My-BMW-App-Charging-Restart-charging-process-after-charging-interruption-F7AHR>
- <https://faq.bmwusa.com/s/article/My-BMW-App-Charging-Charging-history-No-data-available-FR2dc>

## Weitere Beiträge

- [Mein BMW M5 zeigt nach dem Update eine Bremswarnung an. Was sollte ich prüfen lassen?](bmw-m5-g90-brake-warning-after-update.md)
- [Mein M5 G90 ruckt beim elektrischen Einparken. Reicht die Leistungsangabe der Wallbox zur Prüfung des Hinweises?](../../library-306/de/bmw-m5-g90-electric-parking-jerk.md)
