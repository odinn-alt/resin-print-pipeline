"""Island / unsupported-detail check for an ELEGOO .goo, read straight from the sliced file.

Run before a plate goes to USB:
    py -3 -X utf8 "LOG/goo_islands.py" "GOO/Ready/Something.goo"
    py -3 -X utf8 "LOG/goo_islands.py" file.goo --split 73   (two models: report each side of x=73mm)

WHY THIS EXISTS
  A cured region that appears on layer N with no material under it on layer N-1 is floating in
  the vat. It sticks to the FEP instead of the model: a lost tooth/claw/tip, a blemish, or debris
  that wrecks a later layer. Lychee's own island count is not visible from the exported file, so
  this reads the layer images back out of the .goo itself.

GOO LAYER FORMAT (verified against 3 files, 2026-09-20; all layers decode exact + checksum OK)
  Layer table starts at byte 195477. Per layer: uint16 pause, 15 big-endian float32
  (pausePosZ, z, exposure, lightOffDelay, waitAfterCure, waitAfterLift, waitBeforeCure,
  liftDist, liftSpeed, secLiftDist, secLiftSpeed, retractDist, retractSpeed, secRetractDist,
  secRetractSpeed), uint16 PWM, 0x0D0A, uint32 data size, N bytes payload, 0x0D0A.
  Payload framing: [0x55 magic][RLE chunks][1 byte checksum = (~sum(chunks)) & 0xFF].
  Chunk byte0:  bit7-6 type  0=black 1=prev+diff 2=gray in next byte 3=white
                bit5-4 nb    number of EXTRA run-length bytes (0-3)
                bit3-0       the LOW 4 bits of the run length
  Run length = low4 | (extra_bytes_big_endian << 4).   <-- the low nibble is the LOW bits.
  An earlier decoder treated that nibble as the HIGH bits and never skipped the 0x55 magic or
  the checksum byte, so it validated on 0 of 955 layers and silently reported nothing. Any
  number produced by it should be re-measured.
"""
import struct, sys, os, json
import numpy as np
from scipy import ndimage

W, H = 4098, 2560
TOTAL = W * H
PX = 0.035
PX_MM2 = PX * PX
S8 = np.ones((3, 3), bool)

MIN_AREA = 0.03     # mm2 -- below this it is a sub-pixel shell artefact, not a real detail
WEAK_PX = 10        # <= this much contact with the layer below = hanging by a thread
RATIO = 12          # ...and at least this many times bigger than that contact patch
FAIL_AREA = 0.05    # gate: a feature at/above this that stays detached >=2 layers fails


def layer_table(d):
    off = 195477
    out = []
    while off + 70 <= len(d):
        try:
            fl = struct.unpack('>15f', d[off + 2:off + 62])
            if d[off + 64:off + 66] != b'\x0d\x0a':
                break
            sz = struct.unpack('>I', d[off + 66:off + 70])[0]
            if sz <= 0 or off + 70 + sz + 2 > len(d):
                break
        except Exception:
            break
        out.append((fl, d[off + 70:off + 70 + sz]))
        off += 70 + sz + 2
    return out


def decode_bitmap(buf):
    """RLE payload -> HxW bool array (True = cured). None if it does not validate."""
    p = buf[1:-1]
    if buf[0] != 0x55 or ((~sum(p)) & 0xFF) != buf[-1]:
        return None
    i = 0
    n = len(p)
    total = 0
    vals = []
    runs = []
    av = vals.append
    ar = runs.append
    while i < n:
        b = p[i]
        i += 1
        typ = (b >> 6) & 3
        nb = (b >> 4) & 3
        low = b & 0x0F
        if typ == 1:
            i += 1
            val = 1
        elif typ == 2:
            val = 1 if p[i] >= 128 else 0
            i += 1
        else:
            val = 1 if typ == 3 else 0
        if nb:
            ext = 0
            for k in range(nb):
                ext = (ext << 8) | p[i + k]
            i += nb
            rl = low | (ext << 4)
        else:
            rl = low
        if rl == 0 or total + rl > TOTAL:
            return None
        total += rl
        av(val)
        ar(rl)
    if total != TOTAL or i != n:
        return None
    return np.repeat(np.array(vals, np.uint8),
                     np.array(runs, np.int64)).reshape(H, W).view(bool)


def scan(path):
    d = open(path, 'rb').read()
    L = layer_table(d)
    rows = []
    prev = None
    bad = 0
    for idx, (fl, buf) in enumerate(L):
        z = float(fl[1])
        cur = decode_bitmap(buf)
        if cur is None:
            bad += 1
            prev = None
            continue
        if prev is None:
            prev = cur
            continue
        both = cur | prev
        rr = np.any(both, axis=1)
        if rr.any():
            cc_ = np.any(both, axis=0)
            r0, r1 = np.where(rr)[0][[0, -1]]
            c0, c1 = np.where(cc_)[0][[0, -1]]
            a = cur[r0:r1 + 1, c0:c1 + 1]
            b = prev[r0:r1 + 1, c0:c1 + 1]
            lab, n = ndimage.label(a, structure=S8)
            if n:
                area = np.bincount(lab.ravel(), minlength=n + 1)
                ov = np.bincount(lab[b].ravel(), minlength=n + 1)
                for lb in range(1, n + 1):
                    ar_ = area[lb]
                    o = ov[lb]
                    if ar_ * PX_MM2 < MIN_AREA:
                        continue
                    if o == 0:
                        kind = 'detached'
                    elif o <= WEAK_PX and ar_ >= o * RATIO:
                        kind = 'hanging'
                    else:
                        continue
                    ys, xs = np.where(lab == lb)
                    rows.append(dict(kind=kind, layer=idx, z=round(z, 2),
                                     area_mm2=round(ar_ * PX_MM2, 4), contact_px=int(o),
                                     x=round(float((xs.mean() + c0) * PX), 2),
                                     y=round(float((ys.mean() + r0) * PX), 2)))
        prev = cur
    return len(L), bad, rows


def cluster(rows):
    """Group per-layer hits into physical features so one detail reports once."""
    feats = []
    for r in sorted(rows, key=lambda t: t['layer']):
        hit = None
        for f in feats:
            if (abs(r['x'] - f['x']) < 1.6 and abs(r['y'] - f['y']) < 1.6
                    and r['layer'] - f['last_layer'] <= 12):
                hit = f
                break
        if hit:
            hit['n'] += 1
            hit['last_layer'] = r['layer']
            hit['z_top'] = r['z']
            hit['area_max'] = max(hit['area_max'], r['area_mm2'])
            if r['kind'] == 'detached':
                hit['detached'] += 1
        else:
            feats.append(dict(x=r['x'], y=r['y'], z_bot=r['z'], z_top=r['z'], n=1,
                              first_layer=r['layer'], last_layer=r['layer'],
                              area_max=r['area_mm2'],
                              detached=1 if r['kind'] == 'detached' else 0))
    return feats


def main():
    path = sys.argv[1]
    split = None
    if '--split' in sys.argv:
        split = float(sys.argv[sys.argv.index('--split') + 1])
    nlayers, bad, rows = scan(path)
    print("%s: %d layers, %d undecodable" % (os.path.basename(path), nlayers, bad))
    if bad:
        print("  !! undecodable layers -- do not trust this report")
    feats = cluster(rows)
    if split:
        groups = [('x < %.0f mm' % split, [f for f in feats if f['x'] < split]),
                  ('x >= %.0f mm' % split, [f for f in feats if f['x'] >= split])]
    else:
        groups = [('plate', feats)]
    worst = 0
    for name, ff in groups:
        persist = [f for f in ff if f['n'] >= 2 and f['area_max'] >= FAIL_AREA]
        worst = max(worst, len(persist))
        print("\n=== %s ===  %d unsupported features, %d persist >=2 layers"
              % (name, len(ff), len(persist)))
        print("  %9s %6s %6s  %14s   position" % ('area mm2', 'layers', 'detach', 'z range'))
        for f in sorted(ff, key=lambda a: (-a['n'], -a['area_max']))[:15]:
            flag = '  <-- FAILS' if (f['n'] >= 2 and f['area_max'] >= FAIL_AREA) else ''
            print("  %9.3f %6d %6d  %6.2f-%6.2f   x=%6.2f y=%6.2f%s"
                  % (f['area_max'], f['n'], f['detached'], f['z_bot'], f['z_top'],
                     f['x'], f['y'], flag))
    out = os.path.splitext(path)[0] + '_islands.json'
    json.dump(dict(rows=rows, feats=feats), open(out, 'w'), indent=1)
    print("\nwrote %s" % out)
    print("GATE: %s" % ("FAIL - re-support before printing" if worst else "pass"))
    return 1 if worst else 0


if __name__ == '__main__':
    sys.exit(main())
