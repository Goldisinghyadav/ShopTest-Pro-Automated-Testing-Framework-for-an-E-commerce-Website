import openpyxl
from utilities.logger_utility import LoggerUtility

logger = LoggerUtility.get_logger(__name__)

class ExcelUtility:
    @staticmethod
    def get_row_count(file_path, sheet_name):
        try:
            workbook = openpyxl.load_workbook(file_path)
            sheet = workbook[sheet_name]
            return sheet.max_row
        except Exception as e:
            logger.error(f"Error getting row count from {file_path} (sheet: {sheet_name}): {str(e)}")
            raise e

    @staticmethod
    def get_column_count(file_path, sheet_name):
        try:
            workbook = openpyxl.load_workbook(file_path)
            sheet = workbook[sheet_name]
            return sheet.max_column
        except Exception as e:
            logger.error(f"Error getting column count from {file_path} (sheet: {sheet_name}): {str(e)}")
            raise e

    @staticmethod
    def read_cell_data(file_path, sheet_name, row_num, col_num):
        try:
            workbook = openpyxl.load_workbook(file_path)
            sheet = workbook[sheet_name]
            cell_value = sheet.cell(row=row_num, column=col_num).value
            return cell_value if cell_value is not None else ""
        except Exception as e:
            logger.error(f"Error reading cell ({row_num}, {col_num}) from {file_path}: {str(e)}")
            raise e

    @staticmethod
    def write_cell_data(file_path, sheet_name, row_num, col_num, data):
        try:
            workbook = openpyxl.load_workbook(file_path)
            sheet = workbook[sheet_name]
            sheet.cell(row=row_num, column=col_num).value = data
            workbook.save(file_path)
        except Exception as e:
            logger.error(f"Error writing cell ({row_num}, {col_num}) to {file_path}: {str(e)}")
            raise e

    @staticmethod
    def get_sheet_data_as_list(file_path, sheet_name):
        """
        Reads an entire excel sheet and returns it as a list of lists, excluding the header row.
        """
        data_list = []
        try:
            workbook = openpyxl.load_workbook(file_path)
            sheet = workbook[sheet_name]
            rows = sheet.max_row
            cols = sheet.max_column
            
            # Start from row 2 to exclude headers
            for r in range(2, rows + 1):
                row_data = []
                for c in range(1, cols + 1):
                    val = sheet.cell(row=r, column=c).value
                    row_data.append(val if val is not None else "")
                data_list.append(row_data)
                
            return data_list
        except Exception as e:
            logger.error(f"Error loading sheet data as list from {file_path}: {str(e)}")
            raise e
