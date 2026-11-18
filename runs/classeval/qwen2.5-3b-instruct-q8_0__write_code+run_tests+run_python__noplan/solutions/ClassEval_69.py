class PDFHandler:
    def __init__(self, filepaths):
        self.filepaths = filepaths
        self.readers = [PyPDF2.PdfFileReader(fp) for fp in filepaths]

    def merge_pdfs(self, output_filepath):
        merger = PyPDF2.PdfFileMerger()
        for reader in self.readers:
            merger.append(reader)
        with open(output_filepath, 'wb') as f:
            merger.write(f)
        return 'Merged PDFs saved at {output_filepath}'

    def extract_text_from_pdfs(self):
        pdf_texts = []
        for reader in self.readers:
            pdf_texts.append(reader.getPage(0).extractText())
        return pdf_texts
