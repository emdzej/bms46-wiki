import sys, xml.etree.ElementTree as ET
sys.path.insert(0,'/tmp/bms46-scripts')
from parse_maps import maps, parse, load
def decode(xdf, binf):
    d = load(binf); out = {}
    for t in ET.parse(xdf).getroot().iter('XDFTABLE'):
        title = t.findtext('title'); ax = {a.get('id'): a for a in t.findall('XDFAXIS')}
        def read(axis, n):
            e = axis.find('EMBEDDEDDATA')
            if e.get('mmedaddress') is None: return None
            a = int(e.get('mmedaddress'), 16); w = int(e.get('mmedelementsizebits')) // 8
            eq = axis.find('MATH').get('equation')
            return [round(eval(eq, {'X': int.from_bytes(d[a+i*w:a+i*w+w], 'big')}), 4) for i in range(n)]
        z = ax['z'].find('EMBEDDEDDATA')
        rows, cols = int(z.get('mmedrowcount')), int(z.get('mmedcolcount'))
        out[title] = (read(ax['x'], int(ax['x'].findtext('indexcount'))), read(ax['y'], int(ax['y'].findtext('indexcount'))), read(ax['z'], rows*cols), rows, cols)
    return out
W='/tmp/bms46wiki.GE1L/BMS46-Wiki-main'; X='$BIMMERZ/nfsx/docs/bms46/xdf/'
full = decode(X+'BMS46_01119700F000_full.xdf', W+'/full/01119700F000Q2AG.bin')
part = decode(X+'BMS46_01119700F000_partial.xdf', '$DOWNLOADS/e46 87kw.bin')
common = set(full) & set(part)
mism = [k for k in common if full[k] != part[k]]
print('full tables', len(full), 'partial tables', len(part), 'common', len(common), 'full-vs-partial mismatches', len(mism), mism[:3])
print('only in full:', sorted(set(full) - set(part)))
# cross-check raw data bytes vs struct decoder
d = load(W+'/full/01119700F000Q2AG.bin'); bad = 0
for a, e in maps.items():
    m = parse(d, int(a, 16), e)
    title = ('Unknown_%05X' % int(a, 16)) if all(c in '0123456789abcdef' for c in e['name']) and len(e['name']) == 8 else e['name']
    _, _, z, r, c = full[title]
    if r * c != m['nx'] * m.get('nz', 1) or len(z) != r * c: bad += 1
print('dimension mismatches vs struct decoder:', bad)
print('ident:', ''.join(chr(int(v)) for v in full['Calibration ident (Datenstand)'][2]), '| CRC consts read separately')
print('sample Ignition_Normal row0 (partial):', part['Ignition_Normal'][2][:14])
