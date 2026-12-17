"""MAX YOU palette transform: dark neutrals -> violet-tinted; brand blue -> violet.
Applies only to 32-bit ARGB-looking `const` ints (unsigned >= 0x01000000) in gre.smali."""
import re, sys, colorsys

def tf(v):
    a, r, g, b = v>>24, (v>>16)&255, (v>>8)&255, v&255
    h, s, val = colorsys.rgb_to_hsv(r/255, g/255, b/255)
    hd = h*360
    out = None
    if s < 0.30 and 0.03 <= val < 0.32:            # dark neutral -> violet-tinted dark
        s2 = min(0.5, max(0.18, 0.55 - val*1.2))
        out = colorsys.hsv_to_rgb(252/360, s2, val*0.95)
    elif 195 <= hd <= 240 and s >= 0.45 and val >= 0.35:   # brand blue -> violet accent
        out = colorsys.hsv_to_rgb(258/360, min(s, 0.66), min(max(val, 0.78), 0.96))
    if out is None: return v
    R, G, B = (round(x*255) for x in out)
    return (a<<24)|(R<<16)|(G<<8)|B

pat = re.compile(r'^(\s+const(?:/high16|/16)?\s+v\d+,\s+)(-?0x[0-9a-f]+)(.*)$')
def process(path):
    lines = open(path, encoding='utf-8').read().split('\n')
    n = 0
    in_clinit = False
    for i, l in enumerate(lines):
        if l.startswith('.method static synthetic constructor <clinit>'): in_clinit = True
        elif l.startswith('.end method'): in_clinit = False
        if not in_clinit: continue
        m = pat.match(l)
        if not m: continue
        if 'const/high16' in m.group(1): continue
        raw = int(m.group(2), 16) & 0xffffffff
        if raw < 0x01000000: continue
        nv = tf(raw)
        if nv == raw: continue
        sv = nv - (1<<32) if nv >= 0x80000000 else nv
        txt = f'-0x{-sv:x}' if sv < 0 else f'0x{sv:x}'
        lines[i] = m.group(1).replace('const/16','const') + txt   # widen op; drop stale comment
        n += 1
    open(path, 'w', encoding='utf-8').write('\n'.join(lines))
    return n
if __name__ == '__main__':
    print('recolored consts:', process(sys.argv[1]))
