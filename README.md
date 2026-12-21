# Inventory Reorder Report

Turn a CSV stock snapshot into a purchase shortlist. Each target is daily unit sales multiplied by supplier lead time, plus a safety-stock buffer. The report shows only SKUs below target, sorted by shortfall and then SKU.

## Run

Use Python 3.10 or newer. No dependencies are required. The included inventory snapshot is synthetic.

```sh
python3 reorder.py inventory.csv
```

```csv
sku,on_hand,target_stock,order_quantity
PAPER-A4,8,19,11
LABELS-S,3,10,7
```

To save the report, pass a new filename with `--output`. The command exits with an error if that file already exists.

```sh
python3 reorder.py inventory.csv --output purchase-list.csv
```

Use `--min-quantity` to show only SKUs that need at least that many units. For example, `python3 reorder.py inventory.csv --min-quantity 11` shows only PAPER-A4 from the sample. This filters the report without changing the calculated order quantities.

Each input row needs a unique SKU and non-negative whole numbers for on-hand units, daily unit sales, lead time in days, and safety-stock units. Incorrect records produce a line-specific error before the report is printed.

The model assumes steady demand and lead times. It omits outstanding orders, case sizes, and supplier minimums.

## Resume bullet

Built a Python CLI that validates inventory CSV snapshots and calculates reorder quantities from demand, supplier lead time, and safety stock.
