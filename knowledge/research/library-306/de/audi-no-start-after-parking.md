# Mein Audi springt nach dem Parken nicht an. Muss bei U300100 das Steuergerät neu?

[Bei RNG lesen](https://rng-t.com/de/research/audi-no-start-after-parking/)

Leuchtet die Motorkontrollleuchte oder springt der Motor nicht an? Achten Sie darauf, ob das Kombiinstrument angeht und der Anlasser den Motor durchdreht. Vermeiden Sie wiederholte Startversuche. Rufen Sie bei einem Startausfall die Pannenhilfe. Lassen Sie vor dem Löschen der Fehler das Diagnoseprotokoll sichern.

Die US-Serviceinformation 2060565/1 vom September 2020 gilt für A6, A7, A8 und Q8 mit 3.0 TFSI im Modelljahr 2019. Im Motorsteuergerät J623 unter Adresse 0001 ist U300100 statisch gespeichert und lässt sich nicht löschen. Der Eintrag weist auf ein fehlerhaftes Abschalten hin. Audi nennt hier Unterspannung. Deren Ursache ist gesondert zu prüfen. Der Motor kann trotz leuchtender Kontrolllampe anspringen.

Was bedeutet ein dunkles Kombiinstrument?

Bleibt nach der Busruhe das Kombiinstrument dunkel, dreht der Anlasser nicht und bekommt die Werkstatt keine Verbindung zum Fahrzeug, beschreibt 2054355/1 einen anderen Fall mit dem Gateway J533. Fragen Sie nach den erreichbaren Steuergeräten und dem Fehlerstatus. Treffen die Bedingungen für U300100 zu, gleicht die Werkstatt FIN, Teilenummer und Softwarestand mit der Tabelle auf Seite 2 ab und aktualisiert J623 bei Bedarf über SVM. Der Code allein rechtfertigt weder den Tausch des Steuergeräts noch den der Batterie.

Fragen Sie, ob das Diagnosegerät beim Ausfall das Gateway J533 unter Adresse 0019 erreichen konnte. So lässt sich ein Kommunikationsausfall von einem gespeicherten Motorfehler unterscheiden.

Fragen Sie, ob der Eintrag in J623 nach dem Löschversuch der Werkstatt bestehen blieb. Im beschriebenen Fall lässt er sich nicht löschen.

Quellen

Audi 2060565/1

Audi 2054355/1 · J533

- <https://static.nhtsa.gov/odi/tsbs/2020/MC-10180109-0001.pdf>
- <https://static.nhtsa.gov/odi/tsbs/2019/MC-10156501-0001.pdf>

## Weitere Beiträge

- [Mein Audi springt morgens nicht an. Die Batterie sei leer. Was sollte ich vor dem Tausch fragen?](../../library-221/de/audi-overnight-battery-discharge.md)
