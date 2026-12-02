def get_category(self, category_name, default=None, sort_key=None):
    category = self._categories.get(category_name, default)
    if category is default:
        return default
    if sort_key is not None:
        category = sorted(category.values(), key=sort_key)
    else:
        category = list(category.values())
    return category
