from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT


class DocFileHandler:
    def __init__(self, file_path):
        self.file_path = file_path

    def _get_alignment_value(self, alignment):
        if alignment == 'left':
            return WD_PARAGRAPH_ALIGNMENT.LEFT
        elif alignment == 'center':
            return WD_PARAGRAPH_ALIGNMENT.CENTER
        elif alignment == 'right':
            return WD_PARAGRAPH_ALIGNMENT.RIGHT
        else:
            raise ValueError('Invalid alignment value')

    def read_text(self):
        doc = Document(self.file_path)
        return '\n'.join([paragraph.text for paragraph in doc.paragraphs])

    def write_text(self, content, font_size=12, alignment='left'):
        doc = Document()
        paragraph = doc.add_paragraph(content)
        run = paragraph.runs[0]
        run.font.size = Pt(font_size)
        run.alignment = self._get_alignment_value(alignment)
        doc.save(self.file_path)
        return True

    def add_heading(self, heading, level=1):
        doc = Document()
        heading_level = min(level, 6)  # Ensure the heading level is between 1 and 6
        doc.add_heading(heading, level=heading_level)
        doc.save(self.file_path)
        return True

    def add_table(self, data):
        doc = Document()
        table = doc.add_table(rows=len(data), cols=len(data[0]))
        for i, row in enumerate(data):
            for j, cell in enumerate(row):
                table.cell(i, j).text = str(cell)
        doc.save(self.file_path)
        return True
