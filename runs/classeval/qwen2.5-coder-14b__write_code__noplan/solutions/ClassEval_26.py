import csv
class CSVProcessor:
    def __init__(self):
        pass

    def read_csv(self, file_name):
        with open(file_name, mode='r', newline='', encoding='utf-8') as file:
            reader = csv.reader(file)
            title = next(reader)
            data = [row for row in reader]
        return title, data

    def write_csv(self, data, file_name):
        try:
            with open(file_name, mode='w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerows(data)
            return 1
        except Exception as e:
            print(f'Error writing to file: {e}')
            return 0

    def process_csv_data(self, N, save_file_name):
        title, data = self.read_csv(save_file_name)
        if N < 0 or N >= len(title):
            return 0
        new_title = [title[N]]
        new_data = [[row[N].upper()] for row in data]
        new_file_name = f'{save_file_name}_process.csv'
        return self.write_csv([new_title] + new_data, new_file_name)