#!/usr/bin/env python3
"""Calculate available RAM and swap usage from Linux /proc/meminfo"""
import sys
fields = {}
for line in sys.stdin:
    key, _, value = line.partition(':')
    if value.endswith(' kB\n') or value.endswith(' kB'):
        fields[key] = int(value.split()[0])
for label, total, free in [('RAM', 'MemTotal', 'MemAvailable'), ('Swap', 'SwapTotal', 'SwapFree')]:
    if total not in fields or free not in fields:
        sys.exit('Missing '+total+' or '+free)
    size, spare = fields[total], fields[free]
    if not 0 <= spare <= size:
        sys.exit('Invalid memory counters')
    print(f'{label}: {spare/1024:.1f} MiB available of {size/1024:.1f} MiB')
