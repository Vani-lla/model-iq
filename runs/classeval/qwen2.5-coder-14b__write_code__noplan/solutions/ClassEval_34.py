from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT

class DocFileHandler:
    def __init__(self, file_path):
        self.file_path = file_path

    def read_text(self):
        doc = Document(self.file_path)
        full_text = []
        for para in doc.paragraphs:
            full_text.append(para.text)
        return '\n'.join(full_text)

    def write_text(self, content, font_size=12, alignment='left'):
        doc = Document()
        paragraph = doc.add_paragraph(content)
        for run in paragraph.runs:
            run.font.size = Pt(font_size)
        paragraph.alignment = self._get_alignment_value(alignment)
        try:
            doc.save(self.file_path)
            return True
        except Exception as e:
            print(f'Error writing to file: {e}')
            return False

    def add_heading(self, heading, level=1):
        doc = Document(self.file_path)
        try:
            doc.add_heading(heading, level)
            doc.save(self.file_path)
            return True
        except Exception as e:
            print(f'Error adding heading: {e}')
            return False

    def add_table(self, data):
        doc = Document(self.file_path)
        try:
            table = doc.add_table(rows=1, cols=len(data[0]))
            hdr_cells = table.rows[0].cells
            for i, header in enumerate(data[0]):
                hdr_cells[i].text = header
            for row in data[1:]:
                row_cells = table.add_row().cells
                for i, cell in enumerate(row):
                    row_cells[i].text = str(cell)
            doc.save(self.file_path)
            return True
        except Exception as e:
            print(f'Error adding table: {e}')
            return False

    def _get_alignment_value(self, alignment):
        alignment_map = {
            'left': WD_PARAGRAPH_ALIGNMENT.LEFT,
            'center': WD_PARAGRAPH_ALIGNMENT.CENTER,
            'right': WD_PARAGRAPH_ALIGNMENT.RIGHT
        }
        return alignment_map.get(alignment, WD_PARAGRAPH_ALIGNMENT.LEFT)