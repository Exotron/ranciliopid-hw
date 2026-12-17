# Silvia V2 · Prüfung der Netzseite, Entwurf 0.4

**Keine Freigabe zur Fertigung oder zum Betrieb an Netzspannung.** Der KiCad-9-ERC meldet 0 Verstöße. Die XML-Netzliste bestätigt die unten genannten Verbindungen. Diese Prüfung umfasst weder das Layout noch Messungen. Der vorliegende Plan ist vom seit drei Jahren betriebenen Aufbau zu unterscheiden.

## 1 · Spannungsfestigkeit und Schutz

| Sinus, effektiv | Scheitel | Abstand zu 800 V | Verlust je R217–R220 | Spitzenstrom Detektorkette |
|---|---:|---:|---:|---:|
| 207 V | 292,7 V | 507,3 V | 0,179 W | 4,88 mA |
| 230 V | 325,3 V | 474,7 V | 0,220 W | 5,42 mA |
| 253 V | 357,8 V | 442,2 V | 0,267 W | 5,96 mA |

Rechenannahme 230 V ±10 %, ohne Störimpulse. Scheitel = Effektivwert × √2. U308–U310 können bei gesperrtem Lasttriac nahezu die volle Spannung sehen. Das 800-V-Rating von Q1–Q3 schützt sie nicht. RV1 liegt hinter F2 und vor K1. Seine 275 V AC bezeichnen die zulässige Betriebsspannung, keine garantierte Klemmspannung. Lokale Schaltspitzen an Ventil und Pumpe sind zusätzlich zu betrachten.

**U308–U310** sind jetzt MOC3083M. Die Restspannung einschließlich Leiterinduktivität, Toleranzen und Temperatur ist noch nachzuweisen.

F2 ist nur mit „TBD / 250 VAC“ angegeben. Erforderlich sind Gesamtstrom, Einschaltstrom, Leitungsquerschnitt, Sicherungscharakteristik, Ausschaltvermögen und Koordination mit dem konkreten thermisch geschützten Varistor. Bei angenommenen 1100 W an 230 V zieht die Heizung 4,78 A, bei konstantem Widerstand an 253 V schon 5,26 A. Beide K1-Kontakte führen den gesamten Laststrom. Relaisvariante und Schaltvermögen für gemischte Lasten prüfen. Einpolige Sicherung und ausgeschaltetes K1 garantieren keine Spannungsfreiheit. Der Eingang einschließlich RV1 bleibt bei eingespeistem Netz unter Spannung.

## 2 · TRIAC-Treiber und Pumpe

Alle drei Pfade sind gleich aufgebaut. Am Pumpenkanal steuert GPIO6 über Q304 die LED von U310. R332 begrenzt den LED-Strom. Ausgang U310.6 liegt an LA, U310.4 führt über R333 zum Gate, R334 vom Gate zu MT1. Die Pumpe liegt zwischen MT1 und LB.

- Bei angenommenen 4,75 V Versorgung, 1,5 V LED-Spannung, 0,1 V Schalterabfall und 390 Ω +5 % ergeben sich 7,69 mA. Das liegt über den nominellen 5 mA der Optokoppler. Temperatur, Alterung und reale Versorgung bleiben offen.
- **Gate-Strom separat prüfen.** Bei 35 mA Zündstrom laut Einkaufsliste, angenommenen 1,3 V am Gate und 3 V am Optotriac ergibt sich für den leitenden Treiber ein Bedarf von etwa 18,3 V zwischen MT2 und MT1. Rechnung 3 V + 1,3 V + 360 Ω × (35 mA + 1,3 V / 330 Ω). Ein Beispielwert, kein garantierter Zündpunkt. Sperrfenster und Haltestrom des Optotriacs, Quadranten, Einraststrom und Kommutierung des BTA12 sowie Laststromanstieg sind gemeinsam zu prüfen. Pulsbelastbarkeit der 360-Ω-Widerstände ist aus 1 W Dauerleistung nicht ableitbar.
- Serien-RC parallel zu Q2 (R335/C301) und Q3 (R336/C302) vorgesehen. Alle vier Bauteile bleiben unbestückt (DNP). Ob erforderlich, hängt von Last, dV/dt, dI/dt, Störfestigkeit und zulässigem Leckstrom ab. Die Kennzeichnung „Snubberless“ allein entscheidet das nicht.

## 3 · Was die Synchronisation leisten kann

R217–R220 ergeben 60 kΩ. Tabellenwerte vernachlässigen die LED-Spannung. Bei 253 V fallen insgesamt rund 1,07 W an. Die 1-W-Einzelwiderstände wirken für Dauerlast plausibel. Derating im Gehäuse, Spannungsfestigkeit, Impulse und Fehlerfälle bleiben offen.

U206 und U207 sind antiparallel. GPIO17 und GPIO18 lesen die Kollektoren getrennt. Bei 3,3 V und 10 kΩ muss ein Koppler für nahezu LOW rund 0,33 mA aufnehmen. Ein bei 5 mA spezifiziertes Stromübertragungsverhältnis garantiert das Verhalten nahe dem Nulldurchgang nicht. Beide Signale HIGH sind auch bei offenem K1 möglich. Der Detektor befindet sich hinter K1.

Für 50 Hz zunächst nur ganze 20-ms-Perioden auswählen. Eine einzelne gerichtete Anregung pro Periode ist nur bei entsprechend aufgebauter Pumpe zu erwarten. **Die Schaltung misst die Netzpolarität, keinen Pumpenstrom und keinen mechanischen Hub.** Ohne Pumpentyp und Prüfung des realen Stromverlaufs bleiben ausgelassene oder zusätzliche Anregungen möglich. Bei Reset, Synchronverlust oder unplausibler Folge alle Lasten sperren und Wiederanlauf verriegeln. Die Firmware wurde hier nicht geprüft.

## 4 · Freigabekriterien

- Pumpentyp, eingebaute Diode, Einschaltdauer, Ventiltyp und Heizleistung dokumentieren. Bauteilgrenzwerte mit aktuellen Datenblättern abgleichen.
- Abschaltverhalten von K1 inklusive D201 prüfen. Schutzleiter und unabhängige thermische Abschaltung in der Maschine nachweisen.
- Logiktests mit simulierter Netzfolge ausschließlich auf isolierter Kleinspannungsseite. Netzprüfungen durch Elektrofachkraft mit geeigneter isolierter Messtechnik, einschließlich Schaltspitzen, Strom je Pumpenperiode, Fehlzündungen, Übertemperatur, Isolation und Schutzleiter. Kein ungeprüfter Netzaufbau am USB-PC.
- Layout mit Kriech- und Luftstrecken aller Lagen, Kühlkörper, Befestigung, Feuchte und Berührschutz steht aus.

## 5 · Herstellerabgleich mit V2

**Externer Watchdog entfernt.** In Revision 0.1 konnte der MAX6369 über D202 den Bootvorgang unterbrechen (SET=001, je 10–30 ms Startverzögerung und Timeout). In Revision 0.2 entfallen U204, U205, D202 und deren Beschaltung.

R215 hält ARM bei hochohmigem GPIO7 LOW. Ein fest auf HIGH stehender Ausgang kann das Relais dauerhaft freigeben. Die vom Betreiber genannte thermische Sicherung im Heizkreis ersetzt keine Überwachung von Pumpe, Ventil oder Druck. Fehlerfälle einschließlich blockierter Firmware und durchlegiertem Heiztriac unabhängig absichern.

**U308–U310** — [onsemi MOC3043M/D Rev. 4](https://www.onsemi.com/pdf/datasheet/moc3043m-d.pdf) nennt 115-V-Anwendungen und 400 V Spitzensperrspannung. [MOC3083M/D Rev. 2](https://www.onsemi.com/pdf/datasheet/moc3083m-d.pdf) nennt 240-V-Anwendungen und 800 V. Beide haben IFT max. 5 mA unter den Prüfbedingungen und die gleiche funktionale DIP-6-Pinbelegung. Beim MOC3083M ist Pin 5 freizuhalten. Bild 12 zeigt 360 Ω in Serie, 330 Ω am Gate und ein zusätzliches RC-Glied. V2 hat den Serienwiderstand auf der anderen Seite des Optotriacs und optionale unbestückte RC-Glieder für Q2 und Q3. Der Lasttriac im Beispiel ist ein anderer Typ. Die Inhibit-Spannung von typisch 12 V und maximal 20 V ist keine garantierte Zündspannung des Leistungstriac. Die 1 A Stoßstrom gelten für einen nichtperiodischen 60-Hz-Sinuszyklus.

**Q1–Q3** — [ST BTA12, DS2115 Rev. 12, Tabelle der Snubberless-Typen](https://www.st.com/resource/en/datasheet/bta12.pdf) bestätigt für CW bei 25 °C maximal 35 mA Gate-Zündstrom und 1,3 V Gatespannung. Haltestrom maximal 35 mA, Einraststrom in Quadrant I und III maximal 50 mA bei den jeweiligen Prüfbedingungen. Daher die Lasten separat prüfen. [ST AN5114, Abschnitte 3.3.1 und 3.5](https://www.st.com/resource/en/application_note/an5114-controlling-a-triac-with-a-phototriac-stmicroelectronics.pdf) erklärt die Einschaltverzögerung und mögliche Schwingungen bei kleinen induktiven Lasten mit Snubber. Kein universeller RC-Wert für alle drei Kanäle.

**K1** — [Finder Serie 40, Tabelle 40.52](https://www.findernet.com/app/uploads/S40EN.pdf) gibt für die Standardkontakte 8 A Nennstrom, 15 A Spitzenstrom, 2000 VA AC1 und 750 VA AC15 bei 230 V an. Für die empfindliche Gleichstromspule 7.005 gelten 5 V, 50 Ω und 100 mA. Diese Variante ist im V2-Plan noch nicht eindeutig festgelegt. Die beiden Pole sind im Lastkreis in Serie. Der Nennstrom verdoppelt sich nicht.

**Grenzen des Abgleichs** — Für den LTV-817C lieferte die Herstellerseite eine Ablehnungsseite. CTR und Verzögerung bei kleinen Strömen bleiben offen. F2 und RV1 sind noch ohne konkrete Bestellnummer. Weder der Pumpentyp noch Messdaten liegen vor. Der Abgleich ändert keine Schaltungsdatei.
