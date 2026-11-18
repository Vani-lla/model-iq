import zipfile

class ZipFileProcessor:
    def __init__(self, file_name):
        self.file_name = file_name

    def read_zip_file(self):
        with zipfile.ZipFile(self.file_name, 'r') as zip_ref:
            return zip_ref.open('test.txt').read().decode()

    def extract_all(self, output_path):
        with zipfile.ZipFile(self.file_name, 'r') as zip_ref:
            zip_ref.extractall(output_path)
        return True

    def extract_file(self, file_name, output_path):
        with zipfile.ZipFile(self.file_name, 'r') as zip_ref:
            zip_ref.extract(file_name, output_path)
        return True

    def create_zip_file(self, files, output_file_name):
        with zipfile.ZipFile(output_file_name, 'w') as zipf:
            for file in files:
                zipf.write(file)
        return True