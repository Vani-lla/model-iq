class UrlPath:
    def __init__(self):
        self.segments = []
        self.with_end_tag = False

    def add(self, segment):
        self.segments.append(segment)

    @staticmethod
    def fix_path(path):
        return path.strip('/')

    def parse(self, path, charset):
        fixed_path = UrlPath.fix_path(path)
        segments = fixed_path.split('/')
        self.segments = segments
        self.with_end_tag = True