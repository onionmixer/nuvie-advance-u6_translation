#!/usr/bin/env python3
"""Dump one NPC script from Ultima VI converse.a/b (read-only) and show bytes around a text.
usage: python3 -I conv_dump.py <converse file> <text> [context]
"""
import sys, struct

def lzw(data):
    out = bytearray(); bitpos = 0; nbits = 9; d = {}; nxt = 0x102; prev = None
    def get():
        nonlocal bitpos
        b = bitpos >> 3
        v = data[b] | (data[b+1] << 8 if b+1 < len(data) else 0) | (data[b+2] << 16 if b+2 < len(data) else 0)
        v = (v >> (bitpos & 7)) & ((1 << nbits) - 1); bitpos += nbits; return v
    while (bitpos >> 3) < len(data):
        cw = get()
        if cw == 0x101: break
        if cw == 0x100:
            nbits = 9; d = {}; nxt = 0x102
            cw = get()
            if cw == 0x101: break
            prev = bytes([cw]); out += prev; continue
        if cw < 0x100: s = bytes([cw])
        elif cw in d: s = d[cw]
        else: s = prev + prev[:1]
        out += s
        d[nxt] = prev + s[:1]; nxt += 1
        if nxt == (1 << nbits) and nbits < 12: nbits += 1
        prev = s
    return bytes(out)

def items(path):
    raw = open(path, 'rb').read()
    n = 1
    while struct.unpack_from('<I', raw, (n-1)*4)[0] == 0: n += 1
    n = struct.unpack_from('<I', raw, (n-1)*4)[0] // 4
    offs = [struct.unpack_from('<I', raw, i*4)[0] for i in range(n)]
    nz = sorted(set(o for o in offs if o)) + [len(raw)]
    for i, o in enumerate(offs):
        if not o: continue
        end = nz[nz.index(o)+1]
        blk = raw[o:end]
        if len(blk) < 4: continue
        size = struct.unpack_from('<I', blk, 0)[0]
        body = blk[4:] if size == 0 else lzw(blk[4:])
        yield i, body

def main():
    path, text = sys.argv[1], sys.argv[2].encode('latin-1')
    ctx = int(sys.argv[3]) if len(sys.argv) > 3 else 200
    for i, body in items(path):
        p = body.find(text)
        while p >= 0:
            a = max(0, p-ctx); seg = body[a:p+ctx]
            print('== item', i, 'name', body[2:body.find(b'\xf1')][:20], 'at', p)
            print(''.join(chr(c) if 32 <= c < 127 else '<%02X>' % c for c in seg))
            p = body.find(text, p+1)

if __name__ == '__main__':
    main()
