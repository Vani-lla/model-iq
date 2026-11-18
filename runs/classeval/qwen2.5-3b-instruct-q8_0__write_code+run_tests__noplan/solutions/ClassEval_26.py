class CSVProcessor:
    def __init__(self):
        pass

    def read_csv(self, file_name):
        try:
            with open(file_name, mode='r', newline='') as file:
                csv_reader = csv.reader(file)
                title = next(csv_reader)
                data = [row for row in csv_reader]
            return title, data
        except FileNotFoundError:
            return None, None

    def write_csv(self, data, file_name):
        try:
            with open(file_name, mode='w', newline='') as file:
                csv_writer = csv.writer(file)
                csv_writer.writerows(data)
            return 1
        except Exception as e:
            print(f'Error writing CSV: {e}')
            return 0

    def process_csv_data(self, N, save_file_name):
        title, data = self.read_csv(save_file_name)
        if title is None or data is None:
            return 0
        new_data = [row[N].upper() for row in data]
        try:
            with open(save_file_name.replace('.csv', '_process.csv'), mode='w', newline='') as file:
                csv_writer = csv.writer(file)
                csv_writer.writerow(title)
                csv_writer.writerows(zip(title, new_data))
            return 1
        except Exception as e:
            print(f'Error processing CSV: {e}')
            return 0