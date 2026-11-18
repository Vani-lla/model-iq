class CSVProcessor:
    def __init__(self):
        pass

    def read_csv(self, file_name):
        import csv
        with open(file_name, mode='r', newline='') as file:
            reader = csv.reader(file)
            title = next(reader)
            data = [row for row in reader]
        return title, data

    def write_csv(self, data, file_name):
        import csv
        with open(file_name, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerows(data)
        return 1

    def process_csv_data(self, N, save_file_name):
        import csv
        title, data = self.read_csv(save_file_name)
        new_data = [row[N].upper() for row in data]
        new_title = title[N:]
        with open(save_file_name.replace('.csv', '_process.csv'), mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(new_title)
            writer.writerows(zip(new_title, new_data))
        return 1