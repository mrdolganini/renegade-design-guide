# Mein Taycan wird nicht fahrbereit. Liegt es an der Ladesäule?

[Bei RNG lesen](https://rng-t.com/de/research/taycan-not-ready/)

Hat der Ladevorgang gar nicht begonnen, war die 12-V-Batterie erst am Morgen nach Ladeende leer oder lässt sich die Fahrbereitschaft nicht herstellen? Halten Sie Ladeende und Meldung fest. Fehlt die Fahrbereitschaft, rufen Sie die Pannenhilfe. Arbeiten am Hochvoltsystem gehören in die Werkstatt.

Für den Taycan Y1A der Modelljahre 2020–2021 in den USA beschreibt Porsche zwei Fälle. Laut 209/20 kann eine fortbestehende Kommunikation mit der Ladestation den Strombedarf im 12-V-Netz erhöhen. Laut 215/20 kann ein Fehler im Bootloader des Hochvoltbatterie-Steuergeräts (BMC) zur Entladung oder fehlender Fahrbereitschaft führen. Beide Hinweise erklären keinen ausbleibenden Ladestart.

Welche Einträge sprechen für den BMC-Fehler?

Die Werkstatt sollte im Gateway des Fahrzeuganalyseprotokolls VAL alle vier Kombinationen prüfen, U112100 (FF0047, FF004A) und U011200 (FF0004, FF0071). Fehlt eine davon, schließt Porsche diesen Bootloader-Fehler aus. Bei vollständiger Übereinstimmung sind Programmierhistorie und aktuelles BMC-Verfahren anhand der FIN zu prüfen. Beim Modelljahr 2020 konnte E870 auch nach der Aktualisierung angezeigt werden. Der Zustand der 12-V-Batterie ist gesondert zu prüfen.

Die beiden Hauptcodes allein reichen nicht. Bitten Sie um die Angaben in Klammern zu jedem Eintrag.

Notieren Sie das Ladeende und wann die Fahrbereitschaft erstmals ausblieb. Hat der Ladevorgang nie begonnen, geben Sie das ausdrücklich an.

Quellen

Porsche 215/20

Porsche 209/20

- <https://static.nhtsa.gov/odi/tsbs/2021/MC-10186362-0001.pdf>
- <https://static.nhtsa.gov/odi/tsbs/2020/MC-10185117-0001.pdf>

## Weitere Beiträge

- [Warum wechselt mein Taycan beim Anhalten von selbst in N oder P?](../../library-221/de/taycan-shifts-to-neutral-at-stop.md)
