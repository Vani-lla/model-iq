import urllib.parse

class UrlPath:
    def __init__(self):
        self.segments = []
        self.with_end_tag = False

    def add(self, segment):
        self.segments.append(segment)

    def parse(self, path, charset):
        fixed_path = urllib.parse.unquote(path)
        fixed_path = fixed_path.strip('/')
        segments = fixed_path.split('/')
        self.segments = segments
        self.with_end_tag = True

    @staticmethod
def fix_path(path):
    return path.strip('/')