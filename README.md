# linux-meminfo

Calculate available RAM and swap usage from Linux /proc/meminfo.

Use `python3 linux-meminfo.py < /proc/meminfo`. MemAvailable estimates memory usable without swapping.

## Try it

Requires Python 3.10+ with no third-party packages. Run from the downloaded repository.

```sh
python3 linux-meminfo.py < example.txt
```

```text
RAM: 4000.0 MiB available of 8000.0 MiB
Swap: 1000.0 MiB available of 2000.0 MiB
```

Replace example.txt with your own input or pipe text to the script.

## Test

Run `python3 test_cli.py` to check the command line examples.

## Input notes

Saved meminfo samples may contain extra whitespace after the kB unit. The parser now checks the individual fields instead of matching the end of the raw line.
