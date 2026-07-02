"""mdnorm command line: normalize a vendor batch file."""

import argparse
import json
import logging

from mdnorm.diag import DIAG_LEVEL, crash_hint
from mdnorm.normalizer import normalize_batch
from mdnorm.validation import validate_record
from mdnorm.vendors import KNOWN_FEEDS

log = logging.getLogger("mdnorm")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="mdnorm")
    parser.add_argument("batch", help="path to a vendor batch JSON file")
    parser.add_argument("--feed", required=True, choices=KNOWN_FEEDS)
    parser.add_argument("--out", help="write normalized records here (default: stdout)")
    args = parser.parse_args(argv)

    logging.basicConfig(level=DIAG_LEVEL, format="[%(levelname)s] %(message)s")

    with open(args.batch) as fh:
        batch = json.load(fh)["rows"]

    try:
        records = normalize_batch(batch, args.feed)
    except Exception:
        log.log(DIAG_LEVEL, crash_hint())
        raise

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
