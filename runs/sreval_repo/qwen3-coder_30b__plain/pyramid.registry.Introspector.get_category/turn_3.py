def get_category(self, category_name, default=None, sort_key=None):
    import operator
    if sort_key is None:
        sort_key = operator.attrgetter('order')
    category = self._categories.get(category_name)
    if category is None:
        return default
    values = category.values()
    values = sorted(set(values), key=sort_key)
    result = []
    for value in values:
        result.append({
            'introspectable': value,
            'related': self.related(value)
        })
    return result
