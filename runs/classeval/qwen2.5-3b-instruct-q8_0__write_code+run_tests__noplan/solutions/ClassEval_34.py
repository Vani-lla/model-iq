class DocFileHandler:
    def __init__(self, file_path):
        self.file_path = file_path

    def read_text(self):
        document = Document(self.file_path)
        text = '
'.join([paragraph.text for paragraph in document.paragraphs])
        return text

    def write_text(self, content, font_size=12, alignment='left'):
        document = Document()
        paragraph = document.add_paragraph(content)
        paragraph.alignment = self._get_alignment_value(alignment)
        paragraph.style.font.size = Pt(font_size)
        document.save(self.file_path)
        return True

    def add_heading(self, heading, level=1):
        document = Document()
        heading_paragraph = document.add_heading(heading, level)
        document.save(self.file_path)
        return True

    def add_table(self, data):
        document = Document()
        table = document.add_table(rows=1, cols=len(data[0]))
        for i, row in enumerate(data):
            for j, cell_data in enumerate(row):
                table.cell(i, j).text = str(cell_data)
        document.save(self.file_path)
        return True

    def _get_alignment_value(self, alignment):
        if alignment == 'left':
            return WD_PARAGRAPH_ALIGNMENT.LEFT
        elif alignment == 'center':
            return WD_PARAGRAPH_ALIGNMENT.CENTER
        elif alignment == 'right':
            return WD_PARAGRAPH_ALIGNMENT.RIGHT
        else:
            return WD_PARAGRAPH_ALIGNMENT.LEFT