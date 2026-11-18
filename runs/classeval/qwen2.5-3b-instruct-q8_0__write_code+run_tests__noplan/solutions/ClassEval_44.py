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
        return text.replace('  ', ' ').replace('\n', '\n').strip()

    def format_line_html_text(self, html_text):
        soup = BeautifulSoup(html_text, 'html.parser')
        lines = soup.get_text().splitlines()
        formatted_lines = [HtmlUtil.__format_line_feed(line) for line in lines]
        return '
'.join(formatted_lines)

    def extract_code_from_html_text(self, html_text):
        soup = BeautifulSoup(html_text, 'html.parser')
        code_elements = soup.find_all(['pre', 'code'])
        code_texts = [code.get_text() for code in code_elements]
        return code_texts