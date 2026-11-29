from pathlib import Path
import csv
import hashlib

import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
RAW_PATH = BASE_DIR / "data" / "raw" / "orders.csv"
PROCESSED_PATH = BASE_DIR / "data" / "processed" / "orders_clean.csv"

HEADER = [
    "order_id",
    "customer_id",
    "customer_ref",
    "city",
    "category",
    "quantity",
    "unit_price",
    "order_date",
    "status",
    "notes",
]

TEXT_COLUMNS = ["order_id", "customer_id", "customer_ref", "city", "category", "status", "notes"]

MISSING_MARKERS = {"", "n/a", "na", "n.a.", "?", "null", "none", "-", "--", "unknown"}

CITY_MAP = {
    "karachi": "Karachi",
    "khi": "Karachi",
    "lahore": "Lahore",
    "islamabad": "Islamabad",
}

CATEGORY_MAP = {
    "fashion": "Fashion",
    "home": "Home",
    "electronics": "Electronics",
    "grocery": "Grocery",
}

STATUS_MAP = {
    "completed": "completed",
    "complete": "completed",
}

FLAG_COLUMNS = [
    "flag_row_short",
    "flag_row_long",
    "flag_city_standardized",
    "flag_quantity_missing",
    "flag_quantity_malformed",
    "flag_unit_price_missing",
    "flag_order_date_missing",
    "flag_status_missing",
    "flag_repeat_customer_day",
]


def file_sha256(path=RAW_PATH):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def read_raw_rows(path=RAW_PATH):
    with Path(path).open(newline="", encoding="utf-8") as handle:
        reader = csv.reader(handle)
        header = next(reader)
        if header != HEADER:
            raise ValueError(f"Unexpected header: {header}")
        rows = [row for row in reader]
    return rows


def load_raw():
    rows = read_raw_rows()
    records = []
    for line_number, row in enumerate(rows, start=2):
        record = {column: "" for column in HEADER}
        for index, value in enumerate(row[: len(HEADER)]):
            record[HEADER[index]] = value
        extra = row[len(HEADER) :]
        if extra:
            record["notes"] = " | ".join([record["notes"], *extra]).strip(" |")
        record["source_line"] = line_number
        record["_field_count"] = len(row)
        record["_row_short"] = len(row) < len(HEADER)
        record["_row_long"] = len(row) > len(HEADER)
        records.append(record)
    return pd.DataFrame(records)


def is_missing_marker(series):
    return series.fillna("").astype(str).str.strip().str.casefold().isin(MISSING_MARKERS)


def clean_orders(raw):
    work = raw.copy()
    for column in TEXT_COLUMNS:
        work[column] = work[column].astype("string").str.strip()

    city_raw = work["city"]
    city = city_raw.str.casefold().map(CITY_MAP)
    flag_city_standardized = city_raw.notna() & city.notna() & (city_raw != city)

    category_raw = work["category"]
    category = category_raw.str.casefold().map(CATEGORY_MAP)

    quantity_raw = work["quantity"]
    quantity_missing = is_missing_marker(quantity_raw)
    quantity = pd.to_numeric(quantity_raw.where(~quantity_missing), errors="coerce")
    flag_quantity_malformed = (~quantity_missing) & quantity.isna()

    price_raw = work["unit_price"]
    price_missing = is_missing_marker(price_raw)
    price_text = (
        price_raw.str.replace(r"(?i)^\s*rs\.?\s*", "", regex=True)
        .str.replace(",", "", regex=False)
        .str.strip()
    )
    unit_price = pd.to_numeric(price_text.where(~price_missing), errors="coerce")

    date_raw = work["order_date"]
    date_missing = is_missing_marker(date_raw)
    order_date = pd.to_datetime(
        date_raw.where(~date_missing), format="%Y-%m-%d", errors="coerce"
    )

    status_raw = work["status"]
    status_missing = is_missing_marker(status_raw)
    status = status_raw.str.casefold().map(STATUS_MAP)

    notes = work["notes"].replace("", pd.NA)

    flag_repeat_customer_day = work.duplicated(
        subset=["customer_id", "order_date"], keep=False
    ) & order_date.notna()

    clean = pd.DataFrame(
        {
            "source_line": work["source_line"],
            "order_id": work["order_id"],
            "customer_id": work["customer_id"],
            "city": city,
            "category": category,
            "quantity": quantity.round().astype("Int64"),
            "unit_price": unit_price.round(2),
            "order_date": order_date,
            "status": status,
            "notes": notes,
            "flag_row_short": work["_row_short"],
            "flag_row_long": work["_row_long"],
            "flag_city_standardized": flag_city_standardized.fillna(False),
            "flag_quantity_missing": quantity_missing,
            "flag_quantity_malformed": flag_quantity_malformed,
            "flag_unit_price_missing": price_missing,
            "flag_order_date_missing": date_missing,
            "flag_status_missing": status_missing,
            "flag_repeat_customer_day": flag_repeat_customer_day,
        }
    )

    clean = clean.sort_values("source_line").reset_index(drop=True)
    return clean


def write_clean_output(clean, path=PROCESSED_PATH):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    clean.to_csv(path, index=False, date_format="%Y-%m-%d", na_rep="")
    return path


def read_clean(path=PROCESSED_PATH):
    clean = pd.read_csv(
        path,
        dtype={
            "order_id": "string",
            "customer_id": "string",
            "quantity": "Int64",
        },
        parse_dates=["order_date"],
    )
    for flag in FLAG_COLUMNS:
        clean[flag] = clean[flag].astype(bool)
    return clean



def main():
    raw = load_raw()
    clean = clean_orders(raw)
    return write_clean_output(clean)


if __name__ == "__main__":
    main()
