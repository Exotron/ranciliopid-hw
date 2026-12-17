# Silvia V5 · AIO PID V2

[Bestückungsplan](Bestueckung.md) · [Aktuelle Platzierung 1:1](Mechanik.pdf) · [KiCad-Board](SilviaV2.kicad_pcb)

KiCad 9, Entwurf 0.5. SilviaV2.kicad_pro öffnen und im Schaltplan über den Blattnavigator wechseln. Die sechs Funktionsblätter gehören auf eine gemeinsame Platine. Gleichnamige umrandete Netzmarken verbinden die Blätter. Einfache Beschriftungen sind blattlokal. V33 bezeichnet 3,3 V, V5 die abgesicherte 5-V-Schiene.

## Netzsynchronisation und Pumpenfreigabe

K1 trennt beide Lastleiter. Erst nach Freigabe von K1 liegen LA und LB an der Messkette R217–R220 an. U206 und U207 haben antiparallele Eingangs-LEDs. Ihre Transistoren ziehen jeweils einen Eingang gegen GND. Die Polarität bezieht sich auf LA gegenüber LB. Die Testpunkte J207 führen GND, ZPOS und ZNEG.

| ZPOS GPIO17 | ZNEG GPIO18 | Interpretation |
|---|---|---|
| 0 | 1 | LA positiv |
| 1 | 0 | LA negativ |
| 1 | 1 | Bereich am Übergang, Netz aus oder Signalverlust |
| 0 | 0 | Ungültig |

Die Schaltschwellen hängen von Netzspannung, Temperatur, Stromübertragung und Verzögerung der Koppler ab. Die Flanken zeigen keinen exakten Nullzeitpunkt an. Die 60-kΩ-Kette setzt bei 230 V rund 0,88 W um, bei 253 V rund 1,07 W. Spannungsfestigkeit, thermische Reserve und Fehlerfälle einzeln nachweisen.

1. Beim Start alle Lasten sperren. ARM bis zum Abschluss der Selbsttests LOW halten. Nach Schließen von K1 mit gesperrten TRIACs mehrere abwechselnde Halbwellen plausibilisieren. Bei 50 Hz sind die Halbwellen etwa 10 ms lang.
2. Für den ersten Versuch nur vollständige Netzperioden auswählen. Eine Pumpe mit interner Halbwellendiode kann dann pro ausgewählter Periode einen Antriebsimpuls erhalten. Die Ausgangsfenster von GPIO6 müssen den vorgesehenen Übergang abdecken und vor dem nächsten unerwünschten Zündfenster enden. Erst nach Messung freigeben. Kein Phasenanschnitt.
3. Bei ungültiger Folge, Timeout, fehlender Sensorplausibilität oder Reset alle Lastanforderungen und ARM löschen. Keine automatische Wiederfreigabe. Unabhängige Abschaltung und Wiederanlaufsperre sind noch auszulegen.
4. Eine angeforderte Periode ist kein nachgewiesener mechanischer Hub. Pumpentyp, Diode, Leitungsrichtung, Stromverlauf, Mindestansteuerung und hydraulische Antwort prüfen. Druck und Durchfluss dienen zur Prozesskontrolle.

## Schnittstellen

| Funktion | GPIO am S3 |
|---|---|
| Heizung, Ventil, Pumpe, ARM | 4, 5, 6, 7 |
| USB_N, VBUS erkannt bei LOW | 2 |
| I²C SDA, SCL | 15, 16 |
| SPI SCK, MOSI, CS, DC, Reset, Licht | 8, 9, 10, 11, 12, 13 |
| TSIC Boiler, Gruppe | 14, 21 |
| Durchfluss, PWM-Reserve | 38, 47 |
| HX711 links Daten, Takt | 39, 40 |
| HX711 rechts Daten, Takt | 41, 42 |
| USB D−, D+ | 19, 20 |
| UART TX, RX | 43, 44 |

GPIO39–42 belegen die externen JTAG-Pins. USB-Service einplanen. IO35–37 sind für das N16R8 gesperrt. Display mit eigenem Beleuchtungstreiber und 3,3-V-Logik angenommen. J419 erwartet einen digitalen I²C-Tanksensor. J418 erwartet einen Open-Collector-Ausgang. Die TSIC mit 3,3 V versorgen. Beide Brücken einzeln kalibrieren, Gewichte summieren und gemeinsam tarieren. Die separate Auffangschale bleibt außerhalb des Messwegs.

## Vor Layout und Inbetriebnahme

- Hochformat 80 × 150 mm, maximal 35 mm tief. Netzklemmen oben, übrige Anschlüsse links. SK 68/100 samt Haltern innerhalb der Kontur. Passung und Wärmeabfuhr sind offen.
- Kein Fertigungsstand. Footprints, Steckverbinder, Schutzbeschaltung und vollständiger Pinabgleich mit Herstellerdaten stehen aus. Die Symbole für das S3-Modul, FRAM und BTA12 verwenden verwandte Bibliothekstypen.
- U308–U310 sind MOC3083M (800 V). R335/C301 am Ventil und R336/C302 an der Pumpe bleiben unbestückt. Überspannungskoordination und RC-Auslegung siehe [Netzprüfung](Netzpruefung.md).
- Netzsicherung, Relaiskontakte und Spule, Zündstrom bei ungünstigsten Toleranzen, induktive Abschaltung, Snubber, PE, Berührschutz, Isolationsabstände und unabhängige Temperatursicherung fachkundig prüfen. K1 und der ESP32 ersetzen die thermische Sicherung nicht.
- Zuerst ausschließlich die Kleinspannungslogik mit simulierten ZPOS/ZNEG-Signalen prüfen. Netztests und Messung der tatsächlichen Schaltfenster durch eine Elektrofachkraft mit geeigneter isolierter Messtechnik. Keine USB-Verbindung zum PC bei ungeprüftem Netzaufbau.


## Freigabe seit Revision 0.2

GPIO7 steuert über ARM direkt das Gate von Q201. R215 mit 47 kΩ zieht es bei hochohmigem Ausgang gegen GND. Das Verhalten bei Boot, Reset und Unterspannung ist am Gerät zu prüfen. GPIO2 erfasst USB_N. Ein externer Watchdog ist nicht vorhanden. Der interne ESP32-Watchdog sollte die Regelaufgabe überwachen. Diese Firmwarefunktion ist noch nicht umgesetzt.

Bei einem Hänger mit ARM auf HIGH kann K1 angezogen bleiben. Die vorhandene thermische Sicherung im Heizkreis muss unabhängig wirksam bleiben. Sie überwacht weder Pumpenlaufzeit noch Druck. Vor Netzbetrieb unabhängige Abschaltung und Wiederanlaufsperre bewerten und prüfen.

## Gesamtprüfung 0.5

Mit KiCad 9 im Projektordner `python3 pruefen.py` ausführen. Der Test erzeugt die aktuelle [Pinliste](Pinliste_0.5.csv), prüft ausgewählte Netze, ERC, Snubber-DNP und unter Linux die Padnummern der zugewiesenen Bibliotheksfootprints. Die Pinlisten sind für V2 mit versioniert. Die aktuelle Liste lässt sich lokal neu erzeugen. Das PDF mit `kicad-cli sch export pdf -o SilviaV2.pdf SilviaV2.kicad_sch` aktualisieren.

### Änderungen und Grenzen

* Der [TPS62142RGTR](https://www.ti.com/lit/ds/symlink/tps62142.pdf) versorgt V33 aus V5. 2 A Nennstrom gelten bei geeigneter thermischer Auslegung. Die minimale Eingangsspezifikation von 3 V garantiert bei 3 V keine 3,3 V Ausgang. L101 mit 2,2 µH, C101 mit 10 µF und C102 mit 22 µF folgen TI Tabelle 9-2. C107 an AVIN, C108 mit 3,3 nF an SS/TR. C102 direkt an VOS anbinden, kurze Stromschleifen, Massepad verlöten. Den Wandler von den Brückeneingängen trennen.
* [RS-15-5](https://www.meanwell.com/Upload/PDF/RS-15/RS-15-SPEC.PDF) mit 3 A. Bei 2 A auf V33, 5 V Eingang und angenommenen 90 % Wirkungsgrad zieht der Wandler 1,47 A. Vor thermischer Reduktion bleiben 1,53 A für alle direkten 5-V-Lasten zusammen. Displaystrom, Motoranlauf des Lüfters, Kabelabfall und F1 bei Betriebstemperatur prüfen. Die Versorgung der Heizung läuft separat über Netzspannung.
* [MCP23017 DS20001952E](https://ww1.microchip.com/downloads/aemDocuments/documents/APID/ProductDocuments/DataSheets/MCP23017-MCP23S17-16-Bit-IO-Expander-with-Serial-Interface-DS20001952.pdf) führt GPA7 und GPB7 als reine Ausgänge. Der Reservekontakt J522 liegt nun auf GPB6, Pin 7. GPA7 und GPB7 bleiben frei. IODIRA und IODIRB für die belegten Pins auf 0x7F und 0x40 setzen. Vor Ausgangsfreigabe OLATB löschen. Bei blockiertem I²C müssen die direkt angeschlossenen Lasten abschalten. Kein unbegrenztes Warten auf Display oder Expander.
* [USBLC6-2SC6](https://www.st.com/resource/en/datasheet/usblc6-2.pdf) schützt die Datenleitungen. Die Erkennung über Q601 ist aktiv LOW. Software muss die USB-Verbindung entsprechend verwalten. CC-Schutz, Leitungsführung, Steckertyp und USB-Verhalten bei fehlender externer Versorgung noch prüfen. USB bietet keine galvanische Trennung.
* [TPS22917](https://www.ti.com/lit/ds/symlink/tps22917.pdf) gibt die Versorgung V5S für Druck und Durchfluss über PG33 frei. Bei ausgeschaltetem Regler kann PG hochohmig sein. Die Schaltung ist keine unabhängige Abschaltung. Ein- und Ausschaltverläufe am ADC prüfen. R437/R438 bilden 0,5–4,5 V auf 0,30–2,70 V ab. [ADS1115](https://www.ti.com/lit/ds/symlink/ads1115.pdf) mit ±4,096 V Messbereich verwenden. Die zulässigen Pinspannungen bleiben von VDD abhängig. AUX1/2 nur mit begrenzten 3,3-V-Signalen betreiben. Ein-/Ausgangsschutz für den realen Kabelbaum auslegen.
* [HX711](https://cdn.sparkfun.com/datasheets/Sensors/ForceFlex/hx711_english.pdf) mit gebrückter Versorgung und 80 SPS. Gleichtaktfenster bei 3,3 V ungefähr 1,2–2,0 V. Takt HIGH höchstens 50 µs, über 60 µs droht Power-down. Unter Pumpenbetrieb die Zielauflösung am 150-g-Gitter links, mittig und rechts prüfen.
* [ESP32-S3-WROOM-1U-N16R8](https://www.espressif.com/sites/default/files/documentation/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf) bis 65 °C Umgebung. Temperatur am Modul bei Dampf und geschlossenem Gehäuse messen. GPIO4–7 zeigen laut [Espressif Tabelle 2-2](https://www.espressif.com/sites/default/files/documentation/esp32-s3_datasheet_en.pdf) kurz LOW beim Einschalten. Die aktive HIGH-Steuerung und Pulldowns passen dazu. Boot und alle Resetarten praktisch prüfen.

### Offene Arbeiten vor der Fertigung

1. Mechanischer PCB-Entwurf M1 vorhanden, noch ohne Leiterbahnen. 140 von 143 Schaltplansymbolen haben vorläufige Footprints. F1, F2 und RV1 sind offen. Anschlussgehäuse, Freiräume, Isolation, Leitungsaustritt und SK 68/100 im Maßmodell prüfen. Auch Stecker über dem Board dürfen die 35 mm Bautiefe nicht verletzen.
2. Pumpentyp, Ventil, Heizelement, Relaisausführung und Lasten bestimmen. F1, F2, RV1 und Isolationsabstände sind offen. Siehe [Netzprüfung](Netzpruefung.md). Schalter nur potentialfrei. Ausfall von Software, Temperatursensor und Schaltgliedern absichern.
3. Displaytyp, Kabellänge, I²C-Adressen und Pull-ups, FRAM-Gehäuse, TSIC-Abblockung am Sensor, Tankmodul, Waagen und LTV-817C mit finalen Bestellnummern prüfen.
4. Der bestehende PlatformIO-Stand zielt auf az-delivery-devkit-v4. Seine Pins für Heizung, Ventil, Pumpe und Hauptrelais sind 2, 17, 27 und 26. Auf V2 gelten 4, 5, 6 und 7. Alte Firmware keinesfalls auf V2 einsetzen. Ein eigenes S3-Profil, Expander, geteilter I²C-Bus, zwei HX711, ADC, Netzsynchronisation und Fehlerabschaltung sind separat zu implementieren. Erst Logiktests mit Kleinspannung und simulierten Lasten, anschließend fachkundige Geräteprüfung.

## Mechanischer Stand M1 zu Schaltplan 0.5

Das [Board](SilviaV2.kicad_pcb) enthält die vierlagige Kontur 80 × 150 mm, alle 140 zugeordneten Footprints, HS1 als lokales mechanisches Bauteil und vier vorläufige M3-Platinenbohrungen H1 bis H4 sowie vier separate M3-Bohrungen für HS1. Nullpunkt ist die linke obere Ecke der Front. In KiCad zeigen Dwgs.User die Vorderseitenbezeichnungen und Reserven, Cmts.User die Rückseitenbezeichnungen. Die frühere Datei Anschluesse.pdf ist eine überholte Studie. Maßgeblich für M1 ist [Mechanik.pdf](Mechanik.pdf). Leiterbahnen und Flächen fehlen. Die Bestückung umfasst jetzt zwei SMD-Seiten. Fertiger und Preis dafür sind offen.

### Kühlkörper und Auflage

Der [Fischer SK 68](https://www.fischerelektronik.de/web_fischer/de_DE/K%C3%BChlk%C3%B6rper/A01/Strangk%C3%BChlk%C3%B6rper/PR/SK68_/dimensionParameters/index.xhtml) hat laut [Profilzeichnung](https://fischerelektronik.de/media/fischerData/IM/bigweb/sk68_eps.webp) 46 × 33 mm Querschnitt. Vorausgesetzt ist der 100-mm-Zuschnitt. Das lokale VRML-Modell ist eine vereinfachte Platzreserve mit schematischen Rippen, ohne Gewindenuten und Bohrungen. HS1 liegt flach bei x 33,7 bis 79,7 und y 49,7 bis 149,7 mm. Eine Sperrfläche hält Kupfer und Durchkontaktierungen aus diesem Bereich. Sie garantiert keine elektrische Isolation.

HS1 enthält vier unbeschichtete Bohrungen Ø 3,2 mm für M3-Schrauben von der Rückseite. Das Raster beträgt 35,6 × 80 mm mit je 10 mm Abstand zu den Profilenden. Von vorn liegen die Mittelpunkte bei x = 38,9 und 74,5 mm sowie y = 59,7 und 139,7 mm. Die unteren Nuten sind als symmetrisch angenommen. Vor Fertigung am Originalprofil nachmessen, die M3-Seitennut zu den TRIACs ausrichten und Schraubenlänge, Kopf- und Werkzeugfreiheit sowie Freistellungen in der Auflage prüfen.

Die Sperrfläche „SK68 - Montagebereich“ sperrt Leiterbahnen, Vias und Kupferflächen auf allen vier Lagen. Die zugehörige Regel in [SilviaV2.kicad_dru](SilviaV2.kicad_dru) sperrt Pads mit Ausnahme der mechanischen NPTH-Bohrungen von HS1. Bei Verschiebung von HS1 die separate Sperrfläche mitführen.

Die drei stehend vorgesehenen TO-220-Gehäuse zeigen mit der Rückseite zur linken Profilflanke. Die 3,26 mm zwischen Pinreihe und gezeichneter Gehäuserückseite folgen dem generischen KiCad-Footprint. Die tatsächliche Anlagefläche, Nutenhöhe, mögliche Kollisionen mit den Schraubenköpfen, Anschlusslängen, Kontaktierung und die unabhängige Befestigung des schweren Profils müssen am Originalteil geprüft werden. Keine mechanische Last über TRIAC-Beine abtragen. Der Montagefreiraum der Schrauben ist nicht im Modell enthalten.

Die 0,4 mm gelten nur für die ideale Summe aus Leiterplatte und Profil. Eine flache Auflage kollidiert mit den 90 rückseitigen SMD-Positionen und den Lötstellen. Flächige Freistellung oder isolierende Abstandsmontage vorsehen. Taschen erst nach Klärung von Werkstoff, Bauteilhöhen, Schrauben, Isolation, Leitungsaustritt und Fertigungstoleranzen festlegen. Bei leitender Auflage auch Abstände zu den Rändern der Ausschnitte prüfen. Die vier Eckpunkte sind Vorschläge, keine Bohrfreigabe. Besonderes Augenmerk auf die Nähe von H2 zum Netzeingang und von H4 zum Profil richten.

### Prüfergebnis

- KiCad 9.0.2 mit `kicad-cli pcb drc --schematic-parity --format json -o /tmp/silvia-drc.json SilviaV2.kicad_pcb`. Keine gemeldeten Pad-Kurzschlüsse oder überlappenden Bauteilfreiflächen. 366 unverlegte Verbindungen im DRC. Die Netzspannungsabstände wurden noch nicht als spezifische Entwurfsregeln hinterlegt.
- 20 offene DRC-Meldungen. U101 hat zwölf und U102 vier Bohrungen mit 0,20 mm statt der eingestellten Mindestgröße 0,30 mm. J100 hat vier Abstände von 0,1944 mm statt 0,25 mm zwischen mechanischer Bohrung und Pads. Footprint und Herstellerprozess vor Layoutabschluss abgleichen. Keine DRC-Ausnahmen gesetzt.
- Drei Schaltplanabweichungen für F1, F2 und RV1 ohne Footprint. Die Rechtecke dafür sind provisorische Flächen, keine elektrischen Anschlüsse. Die 22 × 12 mm für F2 sind insbesondere für einen Sicherungshalter noch nicht gesichert. Anordnung und Abstände nach Auswahl erneut prüfen.
- Vor der Verdrahtung USB-Pfad und Schaltreglerschleifen optimieren, besonders gegen die HX711. Das Prüfskript pruefen.py prüft den Schaltplan. Es ersetzt weder PCB-DRC noch die mechanische oder thermische Messung.
