class TextFileProcessor:
    def __init__(self, file_path):
        self.file_path = file_path

    def read_file_as_json(self):
        with open(self.file_path, 'r') as file:
            try:
                data = json.load(file)
                return data
            except json.JSONDecodeError:
                return file.read()

    def read_file(self):
        with open(self.file_path, 'r', encoding='utf-8') as file:
            return file.read()

    def write_file(self, content):
        with open(self.file_path, 'w', encoding='utf-8') as file:
            file.write(content)

    def process_file(self):
        with open(self.file_path, 'r', encoding='utf-8') as file:
            content = file.read()
            processed_content = ''.join(filter(str.isalpha, content))
        with open(self.file_path, 'w', encoding='utf-8') as file:
            file.write(processed_content)