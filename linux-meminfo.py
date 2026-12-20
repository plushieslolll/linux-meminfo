#!/usr/bin/env python3
"""Calculate available RAM and swap usage from Linux /proc/meminfo"""
import sys

if sys.argv[1:] in (["-h"], ["--help"]):
    print("Usage: python3 linux-meminfo.py < /proc/meminfo")
    print(__doc__)
    print('Use python3 linux-meminfo.py < /proc/meminfo. MemAvailable estimates memory usable without swapping.')
    print('Example: python3 linux-meminfo.py < example.txt')
    sys.exit(0)

fields = {}
for line in sys.stdin:
    key, _, value = line.partition(':')
    parts = value.split()
    if len(parts) == 2 and parts[1] == 'kB':
        fields[key] = int(parts[0])
for label, total, free in [('RAM', 'MemTotal', 'MemAvailable'), ('Swap', 'SwapTotal', 'SwapFree')]:
    if total not in fields or free not in fields:
        sys.exit('Missing '+total+' or '+free)
    size, spare = fields[total], fields[free]
    if not 0 <= spare <= size:
        sys.exit('Invalid memory counters')
    print(f'{label}: {spare/1024:.1f} MiB available of {size/1024:.1f} MiB')
