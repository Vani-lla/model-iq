from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT

class DocFileHandler:
    def __init__(self, file_path):
        self.file_path = file_path

    def read_text(self):
        doc = Document(self.file_path)
        return ''.join(paragraph.text for paragraph in doc.paragraphs)

    def write_text(self, content, font_size=12, alignment='left'):
        doc = Document()
        p = doc.add_paragraph(content)
        p.alignment = self._get_alignment_value(alignment)
        p.style.font.size = Pt(font_size)
        doc.save(self.file_path)
        return True

    def add_heading(self, heading, level=1):
        doc = Document()
        p = doc.add_heading(heading, level)
        doc.save(self.file_path)
        return True

    def add_table(self, data):
        doc = Document()
        table = doc.add_table(rows=1, cols=len(data[0]))
        for i, row in enumerate(data):
            for j, cell_data in enumerate(row):
                table.cell(i, j).text = str(cell_data)
        doc.save(self.file_path)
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