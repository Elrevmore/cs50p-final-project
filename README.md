# CS50P Final Project: CSV Analysis Tool

#### Video Demo: [https://youtu.be/NZHSm5rUJ_0](https://youtu.be/NZHSm5rUJ_0)

#### Description
The CSV Analysis Tool is a Python program designed to make working with CSV files simple and interactive. Its goal is to allow users of any experience level, including beginners, to load, analyze, and modify CSV files efficiently. The program guides users through each step with clear prompts, providing basic data analysis capabilities without requiring prior programming knowledge. This project combines file handling, data processing, and basic statistics into an easy-to-use command-line interface.

#### Features
- **Load CSV Files:** Users can load any CSV file from their local machine; the program shows the number of rows and lists all columns.
- **Guess Column Types:** Each column is classified as int, float or str by looking at its non-empty values.
- **Summarize Columns:** For numeric columns it shows count, missing values, mean, min and max. For text columns it shows count, missing values, the number of unique values and the 3 most frequent values.
- **Fill Missing Values:** Numeric missing values are replaced with the column mean, while text columns are filled with "N/A". This decision was made to provide a simple yet effective way to handle incomplete datasets.
- **Filter Rows:** Users can filter data using conditional operators (`>`, `<`, `==`, `!=`) to focus on specific subsets of the data. Rows with an empty value in the filtered column are skipped.

#### Files Included
- `project.py` → Main program containing all functions and interactive prompts.
- `test_project.py` → Contains pytest tests for the key functions to ensure correct behavior.
- `requirements.txt` → Notes that no external libraries are required; the program uses only Python's standard library.
- `README.md` → This file, documenting project purpose, features, and usage.

#### Key Functions
The program includes multiple functions, each with a specific role:
1. **parse_csv(path):** Reads the CSV file with Python's built-in csv module and returns the rows as dictionaries along with the column names.
2. **infer_schema(rows, fieldnames):** Guesses the type of each column (int, float or str).
3. **summarize_column(rows, column, col_type):** Prints statistics for a numeric or text column.
4. **fill_missing(rows, column, col_type):** Fills missing numeric values with the mean and text values with "N/A".
5. **filter_rows(rows, column, op, value, col_type):** Returns the rows that match the user-specified condition.

`infer_schema`, `fill_missing` and `filter_rows` are tested in `test_project.py` using `pytest`.

#### Design Decisions
- **Interactive CLI:** Chosen to keep the project beginner-friendly and easy to navigate.
- **Missing Value Handling:** Numeric mean and "N/A" were chosen for simplicity and to ensure no crashes due to missing data.
- **Filtering Mechanism:** Supports common operators (`>`, `<`, `==`, `!=`) to allow flexible data exploration without complex query syntax.

This project provides a foundation for data analysis in Python, combining practical coding skills, file handling, and basic statistics in a single, user-friendly tool.
