# Fault codes

Fault locations of the BMS46, from the production SGBD `bms46ds1` (table `FORTTEXTE`). Inside the firmware every fault is an **index**, and the
fault manager (`0x254CE`) reports it as DS2 code **index + 100** **[verified]**. The index is what the program code and the DTC configuration
tables at `0xA9E4`… use. German texts are BMW's; English is a translation.

| Index | DS2 code | BMW text | English |
|---|---|---|---|
| `0x00` | `0x64` | Ansteuerung Zuendung Zylinder 1 | Output stage ignition cylinder 1 |
| `0x01` | `0x65` | Ansteuerung Zuendung Zylinder 2 | Output stage ignition cylinder 2 |
| `0x02` | `0x66` | Ansteuerung Zuendung Zylinder 3 | Output stage ignition cylinder 3 |
| `0x03` | `0x67` | Ansteuerung Zuendung Zylinder 4 | Output stage ignition cylinder 4 |
| `0x04` | `0x68` | Ansteuerung Einspritzventil Zylinder 1 | Output stage injector cylinder 1 |
| `0x05` | `0x69` | Ansteuerung Einspritzventil Zylinder 2 | Output stage injector cylinder 2 |
| `0x06` | `0x6A` | Ansteuerung Einspritzventil Zylinder 3 | Output stage injector cylinder 3 |
| `0x07` | `0x6B` | Ansteuerung Einspritzventil Zylinder 4 | Output stage injector cylinder 4 |
| `0x08` | `0x6C` | Ansteuerung Elektroluefter | Output stage electric fan |
| `0x0A` | `0x6E` | Ansteuerung Klimakompressor | Output stage A/C compressor |
| `0x0B` | `0x6F` | Ansteuerung Relais Kraftstoffpumpe | Output stage fuel pump relay |
| `0x0C` | `0x70` | Ansteuerung Magnetventil Saugrohr (DISA) | Output stage intake manifold valve (DISA) |
| `0x0D` | `0x71` | Ansteuerung Magnetventil Tankentlueftung | Output stage tank vent (EVAP) valve |
| `0x0E` | `0x72` | Ansteuerung Magnetventil Saugstrahlpumpe | Output stage suction jet pump valve |
| `0x0F` | `0x73` | Ansteuerung Kennfeldkuehlung | Output stage map-controlled thermostat |
| `0x11` | `0x75` | Ansteuerung Leerlaufsteller | Output stage idle control valve |
| `0x12` | `0x76` | Ansteuerung Lambdasondenheizung vor KAT | Output stage lambda heater, pre-cat |
| `0x13` | `0x77` | Signal Drosselklappenpotentiometer | Signal throttle potentiometer |
| `0x14` | `0x78` | Signal Luftmassenmesser | Signal mass air flow sensor |
| `0x15` | `0x79` | Signal Ansauglufttemperatur | Signal intake air temperature |
| `0x16` | `0x7A` | Signal Kuehlmitteltemperatur | Signal coolant temperature |
| `0x17` | `0x7B` | Signal Kuehlwasserauslasstemperatur | Signal radiator outlet temperature |
| `0x18` | `0x7C` | Batteriespannung Hauptrelais | battery voltage, main relay |
| `0x19` | `0x7D` | Signal Lambdasonde vor KAT | Signal lambda sensor pre-cat |
| `0x1A` | `0x7E` | Signal CAN ASC | Signal CAN ASC |
| `0x1B` | `0x7F` | Anforderung CAN ASC | Request CAN ASC |
| `0x1C` | `0x80` | Signal CAN EGS | Signal CAN EGS |
| `0x1D` | `0x81` | Anforderung CAN EGS | Request CAN EGS |
| `0x1E` | `0x82` | Signal CAN IKE | Signal CAN IKE |
| `0x1F` | `0x83` | Signal Geschwindigkeit | Signal vehicle speed |
| `0x20` | `0x84` | Referenzspannung fuer Luftmassenmesser | Reference voltage, mass air flow sensor |
| `0x21` | `0x85` | Referenzspannung fuer Drosselklappenpotentiometer | Reference voltage, throttle potentiometer |
| `0x23` | `0x87` | Signal Nockenwellengeber | Signal camshaft sensor |
| `0x24` | `0x88` | Signal Kurbelwellengeber | Signal crankshaft sensor |
| `0x25` | `0x89` | Signal Klopfsensor 1 | Signal knock sensor 1 |
| `0x26` | `0x8A` | Signal Klopfsensor 2 | Signal knock sensor 2 |
| `0x27` | `0x8B` | Signal Lambdasonde nach KAT | Signal lambda sensor post-cat |
| `0x28` | `0x8C` | Schnittstelle DME - EWS | DME–EWS interface |
| `0x29` | `0x8D` | Lambdaregelung Regelanschlag | lambda control at limit |
| `0x2A` | `0x8E` | Klopf-Regelung-Selbsttest | knock control self-test |
| `0x2B` | `0x8F` | Steuergeraete Selbsttest | ECU self-test |
| `0x2C` | `0x90` | Manipulationsschutz EWS | EWS tamper protection |
| `0x2D` | `0x91` | Aussetzer bei Zylinder 1 | Misfire, cylinder 1 |
| `0x2E` | `0x92` | Aussetzer bei Zylinder 2 | Misfire, cylinder 2 |
| `0x2F` | `0x93` | Aussetzer bei Zylinder 3 | Misfire, cylinder 3 |
| `0x30` | `0x94` | Aussetzer bei Zylinder 4 | Misfire, cylinder 4 |
| `0x31` | `0x95` | Ansteuerung Ventil Sekundaerluft | Output stage secondary air valve |
| `0x32` | `0x96` | Ansteuerung Relais Sekundaerluftpumpe | Output stage secondary air pump relay |
| `0x33` | `0x97` | Sekundaerluftsysstem Plausibilitaet | Secondary air system plausibility |
| `0x34` | `0x98` | SG-Selbsttest E2PROM-Emulation | ECU self-test, EEPROM emulation |
| `0x35` | `0x99` | Ansteuerung Lambdasondenheizung nach KAT | Output stage lambda heater, post-cat |
| `0x37` | `0x9B` | Aussetzer abgasrelevant Summe | Misfire, emissions-relevant, multiple |
| `0x38` | `0x9C` | Aussetzer katschaedigend Zyl.1 | Misfire, catalyst-damaging, cyl 1 |
| `0x39` | `0x9D` | Aussetzer katschaedigend Zyl.2 | Misfire, catalyst-damaging, cyl 2 |
| `0x3A` | `0x9E` | Aussetzer katschaedigend Zyl.3 | Misfire, catalyst-damaging, cyl 3 |
| `0x3B` | `0x9F` | Aussetzer katschaedigend Zyl.4 | Misfire, catalyst-damaging, cyl 4 |
| `0x3C` | `0xA0` | Aussetzer katschaedigend Summe | Misfire, catalyst-damaging, multiple |
| `0x41` | `0xA5` | Katalysatorkonvertierung | Catalyst efficiency |
| `0x42` | `0xA6` | Periodendauer Lambdasonde vor Kat | Lambda sensor pre-cat period |
| `0x45` | `0xA9` | Heizleistung Sonde vor Kat | Heater power, sensor pre-cat |
| `0x46` | `0xAA` | Heizleistung Sonde nach Kat | Heater power, sensor post-cat |
| `0x47` | `0xAB` | Pruefung Kraftstoff-Versorgungssystem | Fuel supply system check |
| — | `0xXY` | Unbekannter Fehlerort | Unknown fault location |

## Fault types

`FARTTEXTE`: the fault type byte reported with each location.

| Code | Text |
|---|---|
| `0x00` | -- |
| `0x01` | Kurzschluss gegen Ubatt oder Gemisch zu fett |
| `0x02` | Kurzschluss gegen Masse oder Gemisch zu mager |
| `0x03` | Unterbrechung oder kein Signal |
| `0x04` | Fettanschlag |
| `0x05` | Mageranschlag |
| `0x06` | EPROM Erase Fehler |
| `0x11` | Kurzschluss Ubatt |
| `0x21` | Signal zu gross |
| `0x31` | Kurzschluss gegen Ubatt oder Unterbrechung |
| `0x41` | Spannung groesser 16,8 V |
| `0x51` | Kurzschluss gegen Ubatt oder Uebertemperatur |
| `0x61` | Fehler bei Flashtest |
| `0x71` | Steuergeraeteausgang Zuendung defekt |
| `0x81` | Abtastfehler |
| `0x91` | Aussetzer |
| `0xA1` | unmoeglicher Resetfehler |
| `0xB1` | Programmierfehler |
| `0xC1` | zuviele ASC2-Botschaften |
| `0xD1` | zuviele INSTR2-Botschaften |
| `0x12` | Kurzschluss gegen Masse |
| `0x22` | Signal zu klein |
| `0x32` | Spannung kleiner 5.7 V |
| `0x42` | Fehler bei RAM-Test |
| `0x52` | Unerlaubter System-Reset |
| `0x62` | Kurzschluss gegen Masse oder Funktionsfehler Elektroluefter |
| `0x72` | Kurzschluss gegen Masse oder Unterbrechung |
| `0x82` | fehlt |
| `0x92` | kein Signal |
| `0xA2` | Startwertprogrammierung fehlt |
| `0xB2` | Fehler beim Loeschen |
| `0xC2` | Erase-Fehler: Bank 1 defekt |
| `0xD2` | Unterbrechung ASC2-Botschaft |
| `0xE2` | Unterbrechung INSTR2-Botschaft |
| `0x13` | Unterbrechung |
| `0x23` | Unterbrechung Primaerkreis |
| `0x33` | Unterbrechung oder Uebertemperatur |
| `0x43` | Unterbrechung QSPI |
| `0x53` | Watchdog-Reset |
| `0x63` | Unterbrechung oder Kurzschluss Masse |
| `0x73` | DME und EWS passen nicht zusammen |
| `0x83` | Erase-Fehler: Bank 2 defekt |
| `0xC3` | Unterbrechung ASC1-Botschaft |
| `0xD3` | Unterbrechung EGS1-Botschaft |
| `0xE3` | Unterbrechung INSTR3-Botschaft |
| `0x14` | unplausibel |
| `0x24` | Uebertemperatur |
| `0x34` | fehlt oder unplausibel |
| `0x44` | gestoert |
| `0x54` | Unterbrechung Sekundaerkreis |
| `0x64` | Erase-Fehler Eprom-Emulation |
| `0x74` | elektrischer Fehler |
| `0x84` | Uebertragung gestoert |
| `0x94` | Manipulation |
| `0xA4` | Klopfbaustein defekt |
| `0xB4` | CRC-Fehler |
| `0xC4` | zuviele ASC1-Botschaften |
| `0xD4` | zuviele EGS1-Botschaften |
| `0xE4` | zuviele INSTR3-Botschaften |
| `0x15` | Fehler steuert MIL an |
| `0x16` | Fehler in Filterung |
| `0x17` | Fehler momentan vorhanden |
| `0x07` | Fehler momentan nicht vorhanden |
| `0x18` | Fehler gilt als sporadisch |
| `0xXY` | unbekannte Fehlerart |
