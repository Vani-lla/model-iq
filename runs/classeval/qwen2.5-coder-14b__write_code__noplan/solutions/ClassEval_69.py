import PyPDF2

class PDFHandler:
    def __init__(self, filepaths):
        self.filepaths = filepaths
        self.readers = [PyPDF2.PdfFileReader(open(fp, 'rb')) for fp in filepaths]

    def merge_pdfs(self, output_filepath):
        writer = PyPDF2.PdfFileWriter()
        for reader in self.readers:
            for page_num in range(reader.numPages):
                writer.addPage(reader.getPage(page_num))
        with open(output_filepath, 'wb') as out_file:
            writer.write(out_file)
        return f'Merged PDFs saved at {output_filepath}'

    def extract_text_from_pdfs(self):
        pdf_texts = []
        for reader in self.readers:
            text = ''
            for page_num in range(reader.numPages):
                text += reader.getPage(page_num).extract_text()
            pdf_texts.append(text)
        return pdf_texts