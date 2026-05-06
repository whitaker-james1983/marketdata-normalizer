"""mdnorm command line: normalize a vendor batch file."""

import argparse
import json

from mdnorm.normalizer import normalize_batch
from mdnorm.vendors import KNOWN_FEEDS
from mdnorm.validation import validate_record


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="mdnorm")
    parser.add_argument("batch", help="path to a vendor batch JSON file")
    parser.add_argument("--feed", required=True, choices=KNOWN_FEEDS)
    parser.add_argument("--out", help="write normalized records here (default: stdout)")
    args = parser.parse_args(argv)

    with open(args.batch) as fh:
        batch = json.load(fh)["rows"]

    records = normalize_batch(batch, args.feed)
    for record in records:
        validate_record(record)

    out = json.dumps(records, indent=2)
    if args.out:
        with open(args.out, "w") as fh:
            fh.write(out + "\n")
    else:
        print(out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
