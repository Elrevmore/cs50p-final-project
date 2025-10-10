# CS50P Final Project: CSV Analysis Tool

#### Video Demo: [https://youtu.be/NZHSm5rUJ_0](https://youtu.be/NZHSm5rUJ_0)

#### Description
The CSV Analysis Tool is a Python program designed to make working with CSV files simple and interactive. Its goal is to allow users of any experience level, including beginners, to load, analyze, and modify CSV files efficiently. The program guides users through each step with clear prompts, providing basic data analysis capabilities without requiring prior programming knowledge. This project combines file handling, data processing, and basic statistics into an easy-to-use command-line interface.

#### Features
- **Load CSV Files:** Users can load any CSV file from their local machine and view all available columns.
- **Preview Data:** Displays the first 5 rows of the loaded CSV to give a quick overview.
- **Summarize Columns:** Automatically calculates statistics for numeric columns (mean, median, standard deviation) and counts unique values for text columns.
- **Fill Missing Values:** Numeric missing values are replaced with the column mean, while text columns are filled with "N/A". This decision was made to provide a simple yet effective way to handle incomplete datasets.
- **Filter Rows:** Users can filter data using conditional operators (`>`, `<`, `==`, `!=`) to focus on specific subsets of the data.
- **Save Modified CSV:** After analysis and modification, users can save their dataset to a new CSV file.

#### Files Included
- `project.py` → Main program containing all functions and interactive prompts.
- `test_project.py` → Contains pytest tests for all key functions to ensure correct behavior.
- `requirements.txt` → Lists all Python libraries required to run the project.
- `README.md` → This file, documenting project purpose, features, and usage.

#### Key Functions
The program includes multiple functions, each with a specific role:
1. **load_csv(filename):** Loads the CSV file into a pandas DataFrame.
2. **summarize_data(df):** Prints statistics for numeric and categorical columns.
3. **fill_missing(df):** Fills missing numeric values with the mean and text values with "N/A".
4. **filter_rows(df, column, operator, value):** Returns a filtered DataFrame based on user-specified conditions.
5. **save_csv(df, filename):** Saves the modified DataFrame to a new CSV file.

These functions are tested in `test_project.py` using `pytest` to ensure that each performs as expected.

#### Design Decisions
- **Interactive CLI:** Chosen to keep the project beginner-friendly and easy to navigate.
- **Missing Value Handling:** Numeric mean and "N/A" were chosen for simplicity and to ensure no crashes due to missing data.
- **Filtering Mechanism:** Supports common operators (`>`, `<`, `==`, `!=`) to allow flexible data exploration without complex query syntax.

This project provides a foundation for data analysis in Python, combining practical coding skills, file handling, and basic statistics in a single, user-friendly tool.
