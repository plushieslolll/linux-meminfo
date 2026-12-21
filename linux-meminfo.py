#!/usr/bin/env python3
"""Calculate available RAM and swap usage from Linux /proc/meminfo"""
import json
import sys

jsonl = sys.argv[1:2] == ['--jsonl']
if jsonl:
    del sys.argv[1]

if sys.argv[1:] in (["-h"], ["--help"]):
    print("Usage: python3 linux-meminfo.py [--jsonl] < /proc/meminfo")
    print(__doc__)
    print('Use --jsonl first for one JSON object per result.')
    print('Use python3 linux-meminfo.py < /proc/meminfo. MemAvailable estimates memory usable without swapping.')
    print('Example: python3 linux-meminfo.py < example.txt')
    sys.exit(0)

pairs = [('RAM', 'MemTotal', 'MemAvailable'), ('Swap', 'SwapTotal', 'SwapFree')]
required = {key for _, total, free in pairs for key in (total, free)}
fields = {}
for line in sys.stdin:
    key, _, value = line.partition(':')
    if key not in required:
        continue
    parts = value.split()
    if len(parts) == 2 and parts[1] == 'kB':
        try:
            fields[key] = int(parts[0])
        except ValueError:
            sys.exit('Invalid counter: ' + key)
for label, total, free in pairs:
    if total not in fields or free not in fields:
        sys.exit('Missing '+total+' or '+free)
    size, spare = fields[total], fields[free]
    if not 0 <= spare <= size:
        sys.exit('Invalid memory counters')
for label, total, free in pairs:
    size, spare = fields[total], fields[free]
    if jsonl:
        print(json.dumps({
            'type': label,
            'total_kib': size,
            'available_kib': spare,
        }, allow_nan=False))
    else:
        print(f'{label}: {spare/1024:.1f} MiB available of {size/1024:.1f} MiB')
