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
        soup = BeautifulSoup(html_text, 'html.parser')
        code_snippets = self.extract_code_from_html_text(html_text)
        for snippet in code_snippets:
            html_text = html_text.replace(snippet, self.CODE_MARK)
        return html_text

    def extract_code_from_html_text(self, html_text):
        soup = BeautifulSoup(html_text, 'html.parser')
        code_snippets = []
        for pre in soup.find_all('pre'):
            code_snippets.extend(pre.stripped_strings)
        return code_snippets

if __name__ == '__main__':
    htmlutil = HtmlUtil()
    html_text = """<html>
    <body>
        <h1>Title</h1>
        <p>This is a paragraph.</p>
        <pre>print('Hello, world!')</pre>
        <p>Another paragraph.</p>
        <pre><code>for i in range(5):
        print(i)</code></pre>
    </body>
    </html>"""
    print(htmlutil.format_line_html_text(html_text))
    print(htmlutil.extract_code_from_html_text(html_text))