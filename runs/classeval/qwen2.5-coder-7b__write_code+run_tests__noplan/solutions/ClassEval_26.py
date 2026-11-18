import csv

class CSVProcessor:
    def __init__(self):
        pass

    def read_csv(self, file_name):
        with open(file_name, mode='r', newline='') as file:
            reader = csv.reader(file)
            title = next(reader)
            data = list(reader)
        return title, data

    def write_csv(self, data, file_name):
        try:
            with open(file_name, mode='w', newline='') as file:
                writer = csv.writer(file)
                writer.writerows(data)
            return 1
        except Exception as e:
            print(e)
            return 0

    def process_csv_data(self, N, save_file_name):
        title, data = self.read_csv(save_file_name)
        new_data = [[row[N].upper()] for row in data]
        new_file_name = save_file_name.replace('.csv', '_process.csv')
        result = self.write_csv([title, new_data], new_file_name)
        return result