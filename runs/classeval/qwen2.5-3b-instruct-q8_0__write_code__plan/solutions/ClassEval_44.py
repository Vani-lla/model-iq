import re
import string
import gensim
from bs4 import BeautifulSoup

class HtmlUtil:
    def __init__(self):
        self.SPACE_MARK = '-SPACE-'
        self.JSON_MARK = '-JSON-'
        self.MARKUP_LANGUAGE_MARK = '-MARKUP_LANGUAGE-'
        self.URL_MARK = '-URL-'
        self.NUMBER_MARK = '-NUMBER-'
        self.TRACE_MARK = '-TRACE-'
        self.COMMAND_MARK = '-COMMAND-'
        self.COMMENT_MARK = '-COMMENT-'
        self.CODE_MARK = '-CODE-'

    @staticmethod
def __format_line_feed(text):
    return re.sub(r'\n+', '\n', text)

    def format_line_html_text(self, html_text):
        formatted_text = __format_line_feed(html_text)
        soup = BeautifulSoup(formatted_text, 'html.parser')
        code_blocks = soup.find_all('pre')
        for block in code_blocks:
            block.string = f'<code>{block.string}</code>'
        return str(soup)

    def extract_code_from_html_text(self, html_text):
        soup = BeautifulSoup(html_text, 'html.parser')
        code_blocks = soup.find_all(self.CODE_MARK)
        extracted_codes = [block.string for block in code_blocks]
        return extracted_codes