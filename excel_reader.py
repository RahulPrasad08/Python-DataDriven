import openpyxl

# --- IMPORTANT: This path must match your file location ---
EXCEL_PATH = r"C:\browserdriver\pythonWebAutomation\DataDriven1\Login.xlsx"
#EXCEL_PATH = r"D:\Python\DataDriven\Login.xlsx"
SHEET_NAME = "Sheet2"


def get_test_data(excel_path=EXCEL_PATH, sheet_name=SHEET_NAME):
    """
    Reads username, password, and expected_result from the specified Excel sheet.

    Returns:
        A list of tuples: [('user1', 'pass1', 'Success'), ...]
    """
    data = []
    try:
        # Load the workbook from the specified path
        workbook = openpyxl.load_workbook(excel_path)
        sheet = workbook[sheet_name]

        # Iterate over rows, starting from row 2 (skipping the header row)
        for row in sheet.iter_rows(min_row=2, values_only=True):
            # Read the first three columns: username (0), password (1), expected_result (2)
            username = str(row[0]).strip()
            password = str(row[1]).strip()
            expected_result = str(row[2]).strip()

            # Append the data tuple to the list
            data.append((username, password, expected_result))

    except FileNotFoundError:
        print(f"\n❌ ERROR: Excel file not found at {excel_path}.")
        raise
    except KeyError:
        print(f"\n❌ ERROR: Sheet '{sheet_name}' not found in the Excel file.")
        raise

    return data

# Note: The output is now a list of data sets, ready for pytest.parametrize.