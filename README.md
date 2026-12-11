# Time Zone Converter

![Python](https://img.shields.io/badge/Python-3.8%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![CLI](https://img.shields.io/badge/Type-CLI-orange)

Convert a date and time between time zones using Python's standard `zoneinfo` module.

## Features
- Converts any date/time between IANA time zones (e.g. Asia/Kolkata to America/New_York)
- Handles daylight saving time correctly via `zoneinfo`
- 10 common zones listed with `--list`
- One-shot CLI mode and interactive mode, plus `--demo`

## How to Run
```bash
python3 time_zone_converter.py --demo
python3 time_zone_converter.py "2026-12-07 11:30" Asia/Kolkata America/New_York
python3 time_zone_converter.py --list
python3 time_zone_converter.py
```

## Example output
```
Time Zone Converter - demo
  2026-12-07 11:30 Asia/Kolkata = 2026-12-07 01:00 EST (America/New_York)
  2026-12-07 11:30 Asia/Kolkata = 2026-12-07 06:00 UTC (UTC)
  2026-12-07 11:30 Asia/Kolkata = 2026-12-07 15:00 JST (Asia/Tokyo)
```

## Author
Shabd Vyas
