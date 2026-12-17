"""Prüft die Revision 0.5 mit KiCad 9 und erzeugt die Pinliste."""
import csv
from pathlib import Path
import re
import subprocess
import tempfile
import xml.etree.ElementTree as ET

base = Path(__file__).resolve().parent
sch = base / 'SilviaV2.kicad_sch'
with tempfile.TemporaryDirectory() as tmp:
    report = Path(tmp) / 'erc.rpt'
    xml = Path(tmp) / 'net.xml'
    subprocess.run(['kicad-cli', 'sch', 'erc', '--exit-code-violations', '-o', report, sch], check=True)
    subprocess.run(['kicad-cli', 'sch', 'export', 'netlist', '--format', 'kicadxml', '-o', xml, sch], check=True)
    a = ET.parse(xml)

parts = {c.get('ref'): c for c in a.findall('.//comp')}
pins = {(i.get('ref'), i.get('pin')): n.get('name') for n in a.findall('.//net') for i in n}
dnp = {r for r,c in parts.items() if c.find("property[@name='dnp']") is not None}
if dnp != {'R335','R336','C301','C302'}:
    raise ValueError(f'Snubber-Bestückung prüfen {dnp}')

def check(ref, expected):
    for pin, net in enumerate(expected.split(), 1):
        actual = pins[ref, str(pin)].split('/')[-1]
        if net == '-' and pins[ref, str(pin)].startswith('unconnected'):
            continue
        if actual != net:
            raise ValueError(f'{ref}.{pin} erwartet {net}, gefunden {actual}')

check('U101','GND V33 EN HEAT VALVE PUMP ARM SDA SCL ZPOS ZNEG SCK DM DP - - MOSI CS DC TFT_RST BL TSIC1 TSIC2 PWM - - BOOT - - - FLOW DL CL DR CR RX TX USB_N - GND GND')
check('U102','SW33 SW33 SW33 PG33 GND GND GND GND SS33 V5 V5 V5 V5 V33 GND GND GND')
check('L101','SW33 V33')
check('C108','SS33 GND')
check('U514','LED1 LED2 CUP FAN OUT1 OUT2 AUX_IN - V33 GND - SCL SDA - GND GND GND EN - - MAIN BREW WATER STEAM ENC_A ENC_B ENC_SW -')
check('U601','V5 GND PG33 - QOD5 V5S')
check('D601','UM GND UP UP VBUS UM')
check('J415','V5S RAW GND')
check('J418','V5S GND FLOW')
check('U413','GND - GND PRESS NTC AUX1 AUX2 V33 SDA SCL')
check('Q201','ARM GND COIL')
check('U206','ZD LB GND ZPOS')
check('U207','LB ZD GND ZNEG')
for idx,h in enumerate('LR'):
    check(f'U{411+idx}',f'V33 - V33 GND GND BG{h} M{h} P{h} GND GND C{h} D{h} - GND V33 V33')
for i,s in enumerate(['HEAT','VALVE','PUMP']):
    ref = f'U{308+i}'
    if parts[ref].findtext('value') != 'MOC3083M':
        raise ValueError(ref)
    check(ref,f'A{s} K{s} - T{s} - LA')
    check(f'Q{i+1}',f'L{s} LA G{s}')
    check(f'Q{302+i}',f'{s} GND K{s}')
    check(f'J{308+i}',f'L{s} LB')

lib = Path('/usr/share/kicad/footprints')
assigned = 0
for ref,part in parts.items():
    fp = part.findtext('footprint')
    if not fp:
        continue
    assigned += 1
    if lib.exists():
        category, name = fp.split(':')
        src = (lib / (category+'.pretty') / (name+'.kicad_mod')).read_text()
        pads = set(re.findall(r'\(pad "([^"]+)"',src))
        missing = {pin for r,pin in pins if r==ref} - pads
        if missing:
            raise ValueError(f'{ref} fehlende Pads {missing}')

with (base/'Pinliste_0.5.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w = csv.writer(f,delimiter=';',lineterminator='\n')
    w.writerow(['Referenz','Bauteil','Pin','Netz gemäß KiCad','Bestückungsstatus','Footprint'])
    for r,k in sorted(pins,key=lambda t:(t[0],len(t[1]),t[1])):
        c = parts[r]
        w.writerow([r,c.findtext('value'),k,pins[r,k],'DNP' if r in dnp else 'Entwurf',c.findtext('footprint')])
print(f'{len(parts)} Bauteile, {len(pins)} Pins, {assigned} Footprints, {len(dnp)} DNP')
