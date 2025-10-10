import csv
import statistics
from collections import Counter

def main():
    filename = input("Enter CSV file path: ").strip()
    rows, fieldnames = parse_csv(filename)

    print(f"\nTotal {len(rows)} rows loaded.")
    print("Columns:")
    for field in fieldnames:
        print("-", field)

    schema = infer_schema(rows, fieldnames)
    print("\nGuessed column types:")
    for field, typ in schema.items():
        print(f"- {field}: {typ}")

    col_to_summarize = input("\nEnter a column name to summarize: ").strip()
    if col_to_summarize in schema:
        summarize_column(rows, col_to_summarize, schema[col_to_summarize])
    else:
        print("Column not found.")

    do_fill = input("\nDo you want to fill missing values? (yes/no): ").strip().lower()
    if do_fill == "yes":
        col_fill = input("Column to fill missing values: ").strip()
        if col_fill in schema:
            rows = fill_missing(rows, col_fill, schema[col_fill])
            print(f"\nMissing values in column '{col_fill}' have been filled.")
        else:
            print("Column not found.")

    do_filter = input("\nDo you want to filter rows? (yes/no): ").strip().lower()
    if do_filter == "yes":
        col_filter = input("Column to filter: ").strip()
        op = input("Operator (>, <, ==, !=): ").strip()
        value = input("Value to compare: ").strip()
        if col_filter in schema:
            filtered_rows = filter_rows(rows, col_filter, op, value, schema[col_filter])
            print(f"\nRows after filter: {len(filtered_rows)}")
            for r in filtered_rows:
                print(r)
        else:
            print("Column not found.")

def parse_csv(path):
    with open(path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        rows = [row for row in reader]
        return rows, reader.fieldnames

def infer_schema(rows, fieldnames):
    schema = {}
    for field in fieldnames:
        types_seen = set()
        for row in rows:
            value = row[field].strip()
            if value == "":
                continue
            try:
                int(value)
                types_seen.add("int")
            except ValueError:
                try:
                    float(value)
                    types_seen.add("float")
                except ValueError:
                    types_seen.add("str")
        if "str" in types_seen:
            schema[field] = "str"
        elif "float" in types_seen:
            schema[field] = "float"
        elif "int" in types_seen:
            schema[field] = "int"
        else:
            schema[field] = "str"
    return schema

def summarize_column(rows, column, col_type):
    values = [row[column].strip() for row in rows]
    non_missing_values = [v for v in values if v != ""]
    missing_count = len(values) - len(non_missing_values)
    if col_type in ["int", "float"]:
        nums = [float(v) for v in non_missing_values]
        mean = statistics.fmean(nums) if nums else 0
        minimum = min(nums) if nums else None
        maximum = max(nums) if nums else None
        print(f"\nSummary for numeric column '{column}':")
        print(f"- Count: {len(values)}")
        print(f"- Missing: {missing_count}")
        print(f"- Mean: {mean}")
        print(f"- Min: {minimum}")
        print(f"- Max: {maximum}")
    else:
        counter = Counter(non_missing_values)
        top3 = counter.most_common(3)
        print(f"\nSummary for text column '{column}':")
        print(f"- Count: {len(values)}")
        print(f"- Missing: {missing_count}")
        print(f"- Unique values: {len(counter)}")
        print(f"- Top 3 most frequent: {top3}")

def fill_missing(rows, column, col_type):
    non_missing_values = [row[column].strip() for row in rows if row[column].strip() != ""]
    if col_type in ["int", "float"]:
        nums = [float(v) for v in non_missing_values]
        mean_value = statistics.fmean(nums) if nums else 0
        for row in rows:
            if row[column].strip() == "":
                row[column] = str(mean_value)
    else:
        for row in rows:
            if row[column].strip() == "":
                row[column] = "N/A"
    return rows

def filter_rows(rows, column, op, value, col_type):
    filtered = []
    for row in rows:
        cell = row[column].strip()
        if cell == "":
            continue
        if col_type in ["int", "float"]:
            cell_val = float(cell)
            value_val = float(value)
        else:
            cell_val = cell
            value_val = value
        if op == ">" and cell_val > value_val:
            filtered.append(row)
        elif op == "<" and cell_val < value_val:
            filtered.append(row)
        elif op == "==" and cell_val == value_val:
            filtered.append(row)
        elif op == "!=" and cell_val != value_val:
            filtered.append(row)
    return filtered

if __name__ == "__main__":
    main()
