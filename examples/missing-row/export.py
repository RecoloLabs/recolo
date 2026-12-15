"""A small CSV exporter with the pagination bug used in the Recolo walkthrough."""

import argparse
import csv
from itertools import islice
from tempfile import TemporaryFile


PAGE_SIZE = 10_000


def export_rows(row_ids, destination):
    writer = csv.writer(destination)
    writer.writerow(["id"])
    page = islice(row_ids, PAGE_SIZE)
    writer.writerows((row_id,) for row_id in page)


def main():
    parser = argparse.ArgumentParser(description="Run the sample export and count its CSV rows.")
    parser.add_argument("rows", type=int, help="number of input records")
    args = parser.parse_args()
    if args.rows < 0:
        parser.error("rows must be zero or greater")

    with TemporaryFile(mode="w+", encoding="utf-8", newline="") as output:
        export_rows(range(1, args.rows + 1), output)
        output.seek(0)
        reader = csv.reader(output)
        next(reader)  # Skip the column heading.
        written = sum(1 for _ in reader)

    print(f"{args.rows:,} rows in.")
    print(f"{written:,} rows out.")


if __name__ == "__main__":
    main()
