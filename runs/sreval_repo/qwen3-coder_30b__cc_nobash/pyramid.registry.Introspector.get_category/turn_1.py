def get_category(self, category_name, default=None, sort_key=None):
    category = self._categories.get(category_name, default)
    if category is not default and sort_key is not None:
        # If we have a sort_key function, return sorted introspectables
        return sorted(category.values(), key=sort_key)
    return category
