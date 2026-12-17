# Bestückungsplan 0.5 · Silvia V5

[Aktuelle mechanische Platzierung](Mechanik.pdf) · Entwurf, keine Bestellliste. Gehäuse sind Platzvorschläge. Padnummern sind geprüft, die herstellerspezifischen Maße, Belastbarkeit und Verfügbarkeit noch offen.

Der Fertiger übernimmt beide SMD-Seiten einschließlich JST-GH. Für USB-C J100 (GCT USB4105) sind zusätzlich die Schirmanker durchkontaktiert zu löten. Mit dem Fertiger abstimmen oder die Anker von Hand fertigstellen. Netzstecker, 5-V-Eingang, Relais, Optokoppler, TRIACs und bedrahtete Widerstände sind für Handmontage vorgesehen. Die TO-220-Ausrichtung hängt vom Kühlprofil ab. Die vier RC-Positionen bleiben leer.

Die vier Phoenix-Contact-Stiftleisten sind Vorschläge für abziehbare Schraubstecker im Raster 5,08 mm. Gegenstecker, Berührschutz, Kodierung und Zulassung der Kombination für die jeweilige Anwendung prüfen. Netzstecker dürfen nicht unter Last gezogen werden. Für den 3-A-Eingang ist JST-VH vorgesehen. Die Signalanschlüsse verwenden JST-GH 1,25 mm. Stromgrenzen je Kontakt, besonders für Display, Licht und Lüfter, vor Auswahl des Kabelbaums prüfen. Das externe 3,5-Zoll-Display wird als 480 × 320 SPI mit I²C-Touch und eigener Beleuchtungsansteuerung angenommen. Die Belegung von J104 ist projektspezifisch.

## Fertiger · 114 Positionen

| Referenzen | Anzahl | Wert | KiCad-Footprint |
|---|---:|---|---|
| R603 | 1 | 100R | Resistor_SMD:R_0805_2012Metric |
| R107 | 1 | 100k | Resistor_SMD:R_0805_2012Metric |
| C104, C106, C409, C410, C413, C414, C417, C418, C519, C601, C603 | 11 | 100n | Capacitor_SMD:C_0805_2012Metric |
| C107 | 1 | 100n AVIN | Capacitor_SMD:C_0805_2012Metric |
| R101, R102, R221, R222, R439, R541, R542, R543, R544, R545, R546, R547, R548, R601, R602 | 15 | 10k | Resistor_SMD:R_0805_2012Metric |
| R437 | 1 | 10k 0.1% | Resistor_SMD:R_0805_2012Metric |
| C412, C416 | 2 | 10n | Capacitor_SMD:C_0805_2012Metric |
| C411, C415 | 2 | 10u | Capacitor_SMD:C_1210_3225Metric |
| C103 | 1 | 10u ESP | Capacitor_SMD:C_1210_3225Metric |
| C101 | 1 | 10u X7R | Capacitor_SMD:C_1210_3225Metric |
| R438 | 1 | 15k 0.1% | Resistor_SMD:R_0805_2012Metric |
| C105 | 1 | 1u | Capacitor_SMD:C_0805_2012Metric |
| C602 | 1 | 1u X7R | Capacitor_SMD:C_0805_2012Metric |
| R105, R106 | 2 | 22R | Resistor_SMD:R_0805_2012Metric |
| C102 | 1 | 22u X7R | Capacitor_SMD:C_1210_3225Metric |
| Q601 | 1 | 2N7002 | Package_TO_SOT_SMD:SOT-23 |
| L101 | 1 | 2u2 XFL4020-222 | Inductor_SMD:L_Coilcraft_XxL4020 |
| R326, R330, R334 | 3 | 330R / TBD | Resistor_SMD:R_1206_3216Metric |
| R324, R328, R332 | 3 | 390R | Resistor_SMD:R_0805_2012Metric |
| C108 | 1 | 3n3 SS | Capacitor_SMD:C_0805_2012Metric |
| R110, R111, R112, R215, R323, R327, R331, R435, R436, R549, R550, R551, R552, R553, R554 | 15 | 47k | Resistor_SMD:R_0805_2012Metric |
| R108, R109, R440 | 3 | 4k7 | Resistor_SMD:R_0805_2012Metric |
| R103, R104 | 2 | 5k1 | Resistor_SMD:R_0805_2012Metric |
| J417 | 1 | ADC 0–3V3 | Connector_JST:JST_GH_BM03B-GHS-TBT_1x03-1MP_P1.25mm_Vertical |
| U413 | 1 | ADS1115 | Package_SO:TSSOP-10_3x3mm_P0.5mm |
| Q201, Q302, Q303, Q304, Q505, Q506, Q507, Q508, Q509, Q510 | 10 | AO3400A | Package_TO_SOT_SMD:SOT-23 |
| SW2 | 1 | BOOT | Button_Switch_SMD:SW_Push_1P1T_NO_CK_KMR2 |
| J411 | 1 | Brücke L | Connector_JST:JST_GH_BM04B-GHS-TBT_1x04-1MP_P1.25mm_Vertical |
| J413 | 1 | Brücke R | Connector_JST:JST_GH_BM04B-GHS-TBT_1x04-1MP_P1.25mm_Vertical |
| J415 | 1 | Druck / 5V | Connector_JST:JST_GH_BM03B-GHS-TBT_1x03-1MP_P1.25mm_Vertical |
| SW1 | 1 | EN | Button_Switch_SMD:SW_Push_1P1T_NO_CK_KMR2 |
| U101 | 1 | ESP32-S3-WROOM-1U-N16R8 | RF_Module:ESP32-S3-WROOM-1U |
| J521 | 1 | Encoder | Connector_JST:JST_GH_BM04B-GHS-TBT_1x04-1MP_P1.25mm_Vertical |
| J418 | 1 | Flow OC | Connector_JST:JST_GH_BM03B-GHS-TBT_1x03-1MP_P1.25mm_Vertical |
| U411, U412 | 2 | HX711 / 80 SPS | Package_SO:SOP-16_3.9x9.9mm_P1.27mm |
| J103 | 1 | I2C | Connector_JST:JST_GH_BM04B-GHS-TBT_1x04-1MP_P1.25mm_Vertical |
| J523 | 1 | LED extern mit R | Connector_JST:JST_GH_BM03B-GHS-TBT_1x03-1MP_P1.25mm_Vertical |
| J524 | 1 | Licht / Lüfter | Connector_JST:JST_GH_BM03B-GHS-TBT_1x03-1MP_P1.25mm_Vertical |
| U103 | 1 | MB85RC256V / 0x50 | Package_SO:SOP-8_3.9x4.9mm_P1.27mm |
| U514 | 1 | MCP23017 | Package_SO:SOIC-28W_7.5x17.9mm_P1.27mm |
| J416 | 1 | NTC SK68 10k | Connector_JST:JST_GH_BM02B-GHS-TBT_1x02-1MP_P1.25mm_Vertical |
| J105 | 1 | PWM 3V3 | Connector_JST:JST_GH_BM02B-GHS-TBT_1x02-1MP_P1.25mm_Vertical |
| J522 | 1 | Reserve | Connector_JST:JST_GH_BM02B-GHS-TBT_1x02-1MP_P1.25mm_Vertical |
| J525 | 1 | Reserve 5V | Connector_JST:JST_GH_BM03B-GHS-TBT_1x03-1MP_P1.25mm_Vertical |
| D503 | 1 | SS14 | Diode_SMD:D_SMA |
| J520 | 1 | Schalter | Connector_JST:JST_GH_BM05B-GHS-TBT_1x05-1MP_P1.25mm_Vertical |
| J104 | 1 | TFT SPI / Touch | Connector_JST:JST_GH_BM12B-GHS-TBT_1x12-1MP_P1.25mm_Vertical |
| U601 | 1 | TPS22917DBV | Package_TO_SOT_SMD:SOT-23-6 |
| U102 | 1 | TPS62142RGTR | Package_DFN_QFN:VQFN-16-1EP_3x3mm_P0.5mm_EP1.68x1.68mm_ThermalVias |
| J412, J414 | 2 | TSIC 306 / 3V3 | Connector_JST:JST_GH_BM03B-GHS-TBT_1x03-1MP_P1.25mm_Vertical |
| J419 | 1 | Tank I2C | Connector_JST:JST_GH_BM04B-GHS-TBT_1x04-1MP_P1.25mm_Vertical |
| J207 | 1 | Test SELV | Connector_JST:JST_GH_BM03B-GHS-TBT_1x03-1MP_P1.25mm_Vertical |
| J102 | 1 | UART 3V3 | Connector_JST:JST_GH_BM03B-GHS-TBT_1x03-1MP_P1.25mm_Vertical |
| J100 | 1 | USB-C Service | Connector_USB:USB_C_Receptacle_GCT_USB4105-xx-A_16P_TopMnt_Horizontal |
| D601 | 1 | USBLC6-2SC6 | Package_TO_SOT_SMD:SOT-23-6 |

## Hand · 22 Positionen

| Referenzen | Anzahl | Wert | KiCad-Footprint |
|---|---:|---|---|
| R217, R218, R219, R220 | 4 | 15k / 1W FR | Resistor_THT:R_Axial_DIN0411_L9.9mm_D3.6mm_P15.24mm_Horizontal |
| D201 | 1 | 1N4007 | Diode_THT:D_DO-41_SOD81_P10.16mm_Horizontal |
| R325, R329, R333 | 3 | 360R / 1W pulse | Resistor_THT:R_Axial_DIN0411_L9.9mm_D3.6mm_P15.24mm_Horizontal |
| Q1, Q2, Q3 | 3 | BTA12-800CW | Package_TO_SOT_THT:TO-220-3_Vertical |
| K1 | 1 | Finder 40.52 / 5V | Relay_THT:Relay_DPDT_Finder_40.52 |
| J308 | 1 | Heizung | Connector_Phoenix_MSTB:PhoenixContact_MSTBA_2,5_2-G-5,08_1x02_P5.08mm_Horizontal |
| U206, U207 | 2 | LTV-817C | Package_DIP:DIP-4_W7.62mm |
| U308, U309, U310 | 3 | MOC3083M | Package_DIP:DIP-6_W7.62mm |
| J309 | 1 | Magnetventil | Connector_Phoenix_MSTB:PhoenixContact_MSTBA_2,5_2-G-5,08_1x02_P5.08mm_Horizontal |
| J206 | 1 | Netz 230 VAC | Connector_Phoenix_MSTB:PhoenixContact_MSTBA_2,5_2-G-5,08_1x02_P5.08mm_Horizontal |
| J310 | 1 | Pumpe | Connector_Phoenix_MSTB:PhoenixContact_MSTBA_2,5_2-G-5,08_1x02_P5.08mm_Horizontal |
| J101 | 1 | RS-15-5 | Connector_JST:JST_VH_S2P-VH_1x02_P3.96mm_Horizontal |

## DNP · 4 Positionen

| Referenzen | Anzahl | Wert | KiCad-Footprint |
|---|---:|---|---|
| R335, R336 | 2 | DNP / Impuls TBD | Resistor_THT:R_Axial_DIN0411_L9.9mm_D3.6mm_P15.24mm_Horizontal |
| C301, C302 | 2 | DNP / RC TBD | Capacitor_THT:C_Rect_L16.5mm_W10.7mm_P15.00mm_MKT |

## Offen · 3 Positionen

| Referenzen | Anzahl | Wert | KiCad-Footprint |
|---|---:|---|---|
| F1 | 1 | PTC / TBD | offen |
| F2 | 1 | TBD / 250 VAC | offen |
| RV1 | 1 | TMOV 275 VAC / TBD | offen |

