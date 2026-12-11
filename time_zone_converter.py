"""Time Zone Converter - convert a date/time between time zones.
Usage:
    python3 time_zone_converter.py --demo
    python3 time_zone_converter.py "2026-12-07 11:30" Asia/Kolkata America/New_York
    python3 time_zone_converter.py          # interactive mode
"""
import sys
from datetime import datetime
from zoneinfo import ZoneInfo, available_timezones

COMMON = ["Asia/Kolkata", "UTC", "America/New_York", "America/Los_Angeles",
          "Europe/London", "Europe/Paris", "Asia/Dubai", "Asia/Singapore",
          "Asia/Tokyo", "Australia/Sydney"]

def convert(dt_text, from_zone, to_zone, fmt="%Y-%m-%d %H:%M"):
    try:
        src = ZoneInfo(from_zone)
        dst = ZoneInfo(to_zone)
    except Exception as e:
        raise ValueError(f"Unknown time zone: {e}")
    dt = datetime.strptime(dt_text.strip(), fmt)
    aware = dt.replace(tzinfo=src)
    return aware.astimezone(dst)

def list_common():
    return COMMON

def demo():
    print("Time Zone Converter - demo")
    for text, f, t in [("2026-12-07 11:30", "Asia/Kolkata", "America/New_York"),
                       ("2026-12-07 11:30", "Asia/Kolkata", "UTC"),
                       ("2026-12-07 11:30", "Asia/Kolkata", "Asia/Tokyo")]:
        print(f"  {text} {f} = {convert(text, f, t).strftime('%Y-%m-%d %H:%M %Z')} ({t})")

def interactive():
    print("Time Zone Converter. Type 'q' to quit.")
    print("Common zones: " + ", ".join(COMMON))
    while True:
        try:
            raw = input("\nEnter date/time (YYYY-MM-DD HH:MM, or q): ").strip()
            if raw.lower() in ("q", "quit", "exit"):
                break
            from_zone = input("From time zone: ").strip()
            to_zone = input("To time zone: ").strip()
            result = convert(raw, from_zone, to_zone)
            print(f"{raw} {from_zone} = {result.strftime('%Y-%m-%d %H:%M %Z')} ({to_zone})")
        except Exception as e:
            print(f"Error: {e}. Check the date format and zone names, e.g. Asia/Kolkata.")
        except KeyboardInterrupt:
            break

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if "--demo" in argv:
        demo(); return 0
    if len(argv) == 1 and argv[0] == "--list":
        print("\n".join(COMMON)); return 0
    if len(argv) == 3:
        try:
            result = convert(argv[0], argv[1], argv[2])
            print(f"{argv[0]} {argv[1]} = {result.strftime('%Y-%m-%d %H:%M %Z')} ({argv[2]})"); return 0
        except Exception as e:
            print(f"Error: {e}"); return 1
    if len(argv) == 1 and argv[0] in ("-h", "--help"):
        print(__doc__); return 0
    interactive(); return 0

if __name__ == "__main__":
    raise SystemExit(main())
