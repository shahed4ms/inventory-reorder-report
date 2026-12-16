"""Print a reorder report from a stock and sales snapshot."""

import argparse
import csv
import sys


def make_report(source):
    reader = csv.DictReader(source)
    if reader.fieldnames != ["sku", "on_hand", "daily_sales", "lead_days", "buffer"]:
        raise ValueError("expected columns: sku,on_hand,daily_sales,lead_days,buffer")

    report = []
    seen = set()
    for row in reader:
        try:
            sku = (row["sku"] or "").strip()
            on_hand, daily_sales, lead_days, buffer = (
                int(row[column]) for column in reader.fieldnames[1:]
            )
        except (TypeError, ValueError) as error:
            raise ValueError(f"line {reader.line_num}: expected four whole numbers") from error
        if None in row or not sku or sku in seen or min(on_hand, daily_sales, lead_days, buffer) < 0:
            raise ValueError(f"line {reader.line_num}: invalid or duplicate stock record")
        seen.add(sku)
        target = daily_sales * lead_days + buffer
        if on_hand < target:
            report.append((sku, on_hand, target, target - on_hand))
    return sorted(report, key=lambda item: (-item[3], item[0]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", help="path to inventory CSV")
    args = parser.parse_args()
    try:
        with open(args.snapshot, encoding="utf-8-sig", newline="") as source:
            report = make_report(source)
    except (OSError, UnicodeError, ValueError, csv.Error) as error:
        parser.exit(2, f"{error}\n")
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["sku", "on_hand", "target_stock", "order_quantity"])
    writer.writerows(report)


if __name__ == "__main__":
    main()
