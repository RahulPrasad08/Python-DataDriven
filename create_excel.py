import openpyxl
import os

# --- IMPORTANT: Ensure this path is correct ---
EXCEL_DIR = r"C:\browserdriver\pythonWebAutomation\DataDriven1"
EXCEL_PATH = os.path.join(EXCEL_DIR, "Login.xlsx")


def create_login_excel():
    """Creates the Login.xlsx file with test data."""

    # Create the directory if it doesn't exist
    os.makedirs(EXCEL_DIR, exist_ok=True)

    workbook = openpyxl.Workbook()
    sheet = workbook.active
    sheet.title = "Sheet2"

    # Header Row
    sheet['A1'] = 'username'
    sheet['B1'] = 'password'
    sheet['C1'] = 'expected_result'

    # Test Data Rows (A2, B2, C2, etc.)
    data = [
        ('standard_user', 'secret_sauce', 'Success'),
        #('wrong_user', 'wrong_password', 'Failure'),
        ('locked_out_user', 'secret_sauce', 'Locked'),
        ('problem_user', 'secret_sauce', 'Success'),
    ]

    for row_num, row_data in enumerate(data, start=2):
        sheet.cell(row=row_num, column=1, value=row_data[0])
        sheet.cell(row=row_num, column=2, value=row_data[1])
        sheet.cell(row=row_num, column=3, value=row_data[2])

    workbook.save(EXCEL_PATH)
    print(f"✅ Excel file created successfully at: {EXCEL_PATH}")


if __name__ == '__main__':
    create_login_excel()