def get_category(self, category_name, default=None, sort_key=None):
    category = self._categories.get(category_name, default)
    if category is default:
        return default
    # Get unique introspectables (remove duplicates)
    introspectables = list(set(category.values()))
    if sort_key is not None:
        introspectables = sorted(introspectables, key=sort_key)
    elif sort_key is None:
        # Sort by order attribute if no sort_key provided
        introspectables = sorted(introspectables, key=lambda x: getattr(x, 'order', 0))
    return introspectables
