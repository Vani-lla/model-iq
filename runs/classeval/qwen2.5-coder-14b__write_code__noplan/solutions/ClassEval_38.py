import openpyxl

class ExcelProcessor:
    def __init__(self):
        pass

    def read_excel(self, file_name):
        workbook = openpyxl.load_workbook(file_name)
        sheet = workbook.active
        data = []
        for row in sheet.iter_rows(values_only=True):
            data.append(row)
        return data

    def write_excel(self, data, file_name):
        workbook = openpyxl.Workbook()
        sheet = workbook.active
        for row in data:
            sheet.append(row)
        try:
            workbook.save(file_name)
            return 1
        except Exception as e:
            print(f'Error writing to file: {e}')
            return 0

    def process_excel_data(self, N, save_file_name):
        data = self.read_excel(save_file_name)
        if not data:
            return 0, save_file_name
        for row in data:
            if len(row) > N:
                row[N] = row[N].upper()
        success = self.write_excel(data, save_file_name)
        return success, save_file_name