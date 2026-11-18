class ArgumentParser:
    def __init__(self):
        self.arguments = {}
        self.required = set()
        self.types = {}

    def parse_arguments(self, command_string):
        import re
        pattern = r'--?([a-zA-Z0-9]+)(?:=([^ ]+))?'
        matches = re.findall(pattern, command_string)
        for arg, value in matches:
            if arg in self.types:
                value = self._convert_type(arg, value)
            self.arguments[arg] = value
        missing_args = self.required - self.arguments.keys()
        if missing_args:
            return False, missing_args
        return True, None

    def get_argument(self, key):
        return self.arguments.get(key, None)

    def add_argument(self, arg, required=False, arg_type=str):
        self.types[arg] = arg_type
        if required:
            self.required.add(arg)

    def _convert_type(self, arg, value):
        if arg in self.types:
            arg_type = self.types[arg]
            if arg_type == int:
                return int(value)
            elif arg_type == bool:
                return value.lower() == 'true'
        return value
