"""Select phases and pack one canonical little-endian binary64 FIR offline."""
import argparse
import struct
from pathlib import Path

def derive(master, factor):
    if factor not in (2, 4, 8, 16) or len(master) != 65537 * 8:
        raise ValueError('expected 65,537 binary64 coefficients and a factor of 2, 4, 8 or 16')
    stride = 16 // factor
    center = 32768
    radius = center // stride
    source = memoryview(master)
    indices = range(center - stride*radius, center + stride*radius + 1, stride)
    raw = b''.join(source[8*i:8*i+8] for i in indices)
    taps = [word[0] for word in struct.iter_unpack('<d', raw)]
    if taps[radius] != 1 or taps != taps[::-1] or any(taps[j] for j in range(0,len(taps),factor) if j != radius):
        raise ValueError('invalid center, symmetry or analytical zeros')
    packed = bytearray()
    for j in range(2048):
        start = j * factor
        for p in range(1, factor // 2):
            a, b = taps[start + factor - p], taps[start + p]
            packed.extend(struct.pack('<dd', a + b, a - b))
        packed.extend(struct.pack('<d', taps[start + factor // 2]))
    return raw, bytes(packed)

def select_packed(packed_master, factor):
    """Select the already rounded mirrored phase pairs as opaque FP64 words."""
    if factor not in (2, 4, 8, 16) or len(packed_master) != 2048 * 15 * 8:
        raise ValueError('expected 2,048 rows of fifteen FP64 weights')
    stride = 16 // factor
    columns = []
    for p in range(1, factor // 2):
        first = 2 * (stride*p - 1)
        columns.extend((first, first+1))
    columns.append(14)
    words = memoryview(packed_master)
    selected = bytearray()
    for base in range(0, 2048*15, 15):
        for col in columns:
            offset = 8 * (base + col)
            selected.extend(words[offset:offset+8])
    return bytes(selected)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('master', type=Path)
    parser.add_argument('output_directory', type=Path)
    parser.add_argument('--packed-master', type=Path, help='optional matching 16× direct-packed companion for byte-compatible deployment')
    args = parser.parse_args()
    args.output_directory.mkdir(parents=True, exist_ok=True)
    master = args.master.read_bytes()
    direct_master = args.packed_master.read_bytes() if args.packed_master else None
    if direct_master is not None:
        _, half = derive(master, 2)
        if select_packed(direct_master, 2) != half:
            parser.error('the companion half-phase coefficients do not match the dense master')
    for factor in (2, 4, 8, 16):
        raw, packed = derive(master, factor)
        if direct_master is not None:
            packed = select_packed(direct_master, factor)
        (args.output_directory / f'L{factor}.f64').write_bytes(raw)
        (args.output_directory / f'L{factor}.packed').write_bytes(packed)
