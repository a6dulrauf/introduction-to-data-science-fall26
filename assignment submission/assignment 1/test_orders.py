import pandas as pd

from clean_orders import (
    FLAG_COLUMNS,
    PROCESSED_PATH,
    RAW_PATH,
    file_sha256,
    read_clean,
)


RAW_SHA256 = "290cb893a8e6556deb75dcf43a122e4b1051101eb6f5816cb55953b3f895c367"
VALID_CITIES = {"Karachi", "Lahore", "Islamabad"}
VALID_CATEGORIES = {"Fashion", "Home", "Electronics", "Grocery"}
EXPECTED_FLAG_COUNTS = {
    "flag_row_short": 1,
    "flag_row_long": 1,
    "flag_city_standardized": 26,
    "flag_quantity_missing": 2,
    "flag_quantity_malformed": 1,
    "flag_unit_price_missing": 3,
    "flag_order_date_missing": 5,
    "flag_status_missing": 1,
    "flag_repeat_customer_day": 4,
}


def test_raw_file_untouched():
    assert file_sha256(RAW_PATH) == RAW_SHA256


def test_row_count_and_ids():
    clean = read_clean()
    assert PROCESSED_PATH.exists()
    assert len(clean) == 200
    assert clean["order_id"].nunique() == 200
    assert clean["source_line"].is_unique


def test_schema():
    clean = read_clean()
    required = {"order_id", "customer_id", "city", "category", "quantity", "unit_price", "order_date", "status", "notes"}
    assert required.issubset(clean.columns)
    assert "customer_ref" not in clean.columns


def test_key_columns_complete():
    clean = read_clean()
    assert clean["order_id"].notna().all()
    assert clean["customer_id"].notna().all()
    assert clean["city"].notna().all()
    assert clean["category"].notna().all()


def test_category_check():
    clean = read_clean()
    assert set(clean["category"].unique()) <= VALID_CATEGORIES
    assert set(clean["city"].unique()) <= VALID_CITIES


def test_quantity_range():
    quantity = read_clean()["quantity"].dropna()
    assert ((quantity % 1) == 0).all()
    assert quantity.between(1, 20).all()


def test_unit_price_range():
    price = read_clean()["unit_price"].dropna()
    assert (price > 0).all()
    assert (price <= 20000).all()


def test_order_date_range():
    dates = read_clean()["order_date"].dropna()
    assert dates.between("2026-01-01", "2026-12-31").all()


def test_status_values():
    status = read_clean()["status"].dropna()
    assert (status == "completed").all()


def test_flags_are_boolean_and_counted():
    clean = read_clean()
    assert set(FLAG_COLUMNS).issubset(clean.columns)
    for flag in FLAG_COLUMNS:
        assert clean[flag].dtype == bool
        assert int(clean[flag].sum()) == EXPECTED_FLAG_COUNTS[flag]


def test_malformed_rows_are_traceable():
    clean = read_clean()
    assert clean.loc[clean["flag_row_short"], "order_id"].tolist() == ["1040"]
    assert clean.loc[clean["flag_row_long"], "order_id"].tolist() == ["1121"]
    assert clean.loc[clean["order_id"] == "1121", "notes"].item() == "unexpected"


def test_missing_flags_match_missing_values():
    clean = read_clean()
    assert not clean.loc[clean["flag_order_date_missing"], "order_date"].notna().any()
    assert clean.loc[clean["flag_quantity_malformed"], "order_id"].tolist() == ["1054"]
    assert clean.loc[clean["flag_unit_price_missing"], "order_id"].tolist() == ["1023", "1077", "1140"]


def test_no_duplicate_rows():
    clean = read_clean()
    assert not clean.drop(columns=["source_line", "order_id"]).duplicated().any()


TESTS = [
    ("raw file untouched", test_raw_file_untouched),
    ("row count and unique ids", test_row_count_and_ids),
    ("schema and dropped duplicate column", test_schema),
    ("key columns complete", test_key_columns_complete),
    ("category and city check", test_category_check),
    ("quantity range", test_quantity_range),
    ("unit price range", test_unit_price_range),
    ("order date range", test_order_date_range),
    ("status check", test_status_values),
    ("flag columns and counts", test_flags_are_boolean_and_counted),
    ("malformed rows traceable", test_malformed_rows_are_traceable),
    ("missing flags match", test_missing_flags_match_missing_values),
    ("no duplicate rows", test_no_duplicate_rows),
]


if __name__ == "__main__":
    for name, test in TESTS:
        test()
        print(f"PASS {name}")
    print(f"All {len(TESTS)} data tests passed on {PROCESSED_PATH.name}")
