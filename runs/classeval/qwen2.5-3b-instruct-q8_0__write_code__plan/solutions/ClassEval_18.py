class CamelCaseMap:
    def __init__(self):
        self._data = {}

    def _convert_key(self, key):
        return key.replace('_', ' ').title().replace(' ', '')

    @staticmethod
def _to_camel_case(key):
    return CamelCaseMap._convert_key(key)

    def __getitem__(self, key):
        return self._data[CamelCaseMap._to_camel_case(key)]

    def __setitem__(self, key, value):
        self._data[CamelCaseMap._to_camel_case(key)] = value

    def __delitem__(self, key):
        del self._data[CamelCaseMap._to_camel_case(key)]

    def __iter__(self):
        return iter(self._data)

    def __len__(self):
        return len(self._data)