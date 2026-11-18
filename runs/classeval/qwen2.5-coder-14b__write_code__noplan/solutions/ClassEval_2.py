class ArgumentParser:
    def __init__(self):
        self.arguments = {}
        self.required = set()
        self.types = {}

    def parse_arguments(self, command_string):
        import re
        args = re.findall(r'--?([^= ]+)(?:=(.*?))?', command_string)
        for arg, value in args:
            if value:
                self.arguments[arg] = self._convert_type(arg, value)
            else:
                self.arguments[arg] = True
        missing_args = self.required - self.arguments.keys()
        if missing_args:
            return False, missing_args
        return True, None

    def get_argument(self, key):
        return self.arguments.get(key)

    def add_argument(self, arg, required=False, arg_type=str):
        self.types[arg] = arg_type
        if required:
            self.required.add(arg)

    def _convert_type(self, arg, value):
        arg_type = self.types.get(arg, str)
        try:
            return arg_type(value)
        except (ValueError, TypeError):
            return value