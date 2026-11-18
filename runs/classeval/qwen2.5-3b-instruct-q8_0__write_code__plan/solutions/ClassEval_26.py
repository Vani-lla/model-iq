class CSVProcessor:
    def __init__(self):
        pass

    def read_csv(self, file_name):
        with open(file_name, mode='r', newline='') as file:
            csv_reader = csv.reader(file)
            title = next(csv_reader)
            data = [row for row in csv_reader]
        return title, data

    def write_csv(self, data, file_name):
        with open(file_name, mode='w', newline='') as file:
            csv_writer = csv.writer(file)
            csv_writer.writerows(data)
        return 1

    def process_csv_data(self, N, save_file_name):
        title, data = self.read_csv(save_file_name)
        processed_data = [[row[N].upper() for row in data]]
        with open(save_file_name + '_process.csv', mode='w', newline='') as file:
            csv_writer = csv.writer(file)
            csv_writer.writerows(processed_data)
        return 1