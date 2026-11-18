class UrlPath:
    def __init__(self):
        self.segments = []
        self.with_end_tag = False

    def add(self, segment):
        self.segments.append(segment)

    def parse(self, path, charset):
        path = path.strip('/')
        segments = path.split('/')
        self.segments = segments
        self.with_end_tag = path.endswith('/')

    @staticmethod
def fix_path(path):
    return path.strip('/')