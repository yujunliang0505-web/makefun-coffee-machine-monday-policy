"""The coffee machine cites its Monday policy, in writing."""

from pathlib import Path

LINE = (
    "Per my Monday policy, the first cup is a performance review: you "
    "descaled me in March, so today we both find out what 'eventually' "
    "tastes like."
)
GATE = 160


def main():
    if not 1 <= len(LINE) <= GATE:
        raise SystemExit(f"line is {len(LINE)} chars, gate is 1..{GATE}")
    for spot in (Path("/output"), Path(__file__).resolve().parent / "output"):
        try:
            spot.mkdir(parents=True, exist_ok=True)
            filed = spot / "entry.txt"
            filed.write_text(LINE + "\n", encoding="utf-8")
        except OSError:
            continue
        print(f"{filed} ({len(LINE)} chars): {LINE}")
        return
    raise SystemExit("no folder would accept the entry")


if __name__ == "__main__":
    main()
