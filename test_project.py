import pytest
from project import infer_schema, fill_missing, filter_rows

# Original test data (never modified)
original_rows = [
    {"Name": "Alice", "Age": "25", "Score": "85.5", "City": "New York"},
    {"Name": "Bob", "Age": "", "Score": "90.0", "City": "Los Angeles"},
    {"Name": "Charlie", "Age": "30", "Score": "", "City": ""},
]

fieldnames = ["Name", "Age", "Score", "City"]

def test_infer_schema():
    # Use a fresh copy
    rows = [row.copy() for row in original_rows]
    schema = infer_schema(rows, fieldnames)
    assert schema["Name"] == "str"
    assert schema["Age"] == "int"
    assert schema["Score"] == "float"
    assert schema["City"] == "str"

def test_fill_missing():
    rows = [row.copy() for row in original_rows]
    # Fill missing Age and City
    filled_rows = fill_missing(rows, "Age", "int")
    filled_rows = fill_missing(filled_rows, "City", "str")

    # Check that missing Age is filled with mean
    assert filled_rows[1]["Age"] == "27.5"  # mean of 25 and 30
    # Check that missing City is filled with "N/A"
    assert filled_rows[2]["City"] == "N/A"

def test_filter_rows():
    rows = [row.copy() for row in original_rows]  # fresh copy
    schema = infer_schema(rows, fieldnames)

    # Filter rows where Age > 26 (should only include Charlie)
    filtered = filter_rows(rows, "Age", ">", "26", schema["Age"])
    assert len(filtered) == 1
    assert filtered[0]["Name"] == "Charlie"

    # Filter rows where City is not empty (should include Alice and Bob)
    filtered_city = filter_rows(rows, "City", "!=", "", schema["City"])
    assert len(filtered_city) == 2
    assert filtered_city[0]["Name"] == "Alice"
    assert filtered_city[1]["Name"] == "Bob"

if __name__ == "__main__":
    pytest.main()
