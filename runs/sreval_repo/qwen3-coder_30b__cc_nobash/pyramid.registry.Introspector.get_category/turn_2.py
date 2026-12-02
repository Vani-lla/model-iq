def get_category(self, category_name, default=None, sort_key=None):
    category = self._categories.get(category_name, default)
    if category is not default:
        # Get all introspectables from the category (removing duplicates is not needed
        # since they're the same objects, but we need to extract them from dict values)
        introspectables = list(category.values())
        if sort_key is not None:
            # Use provided sort_key function
            return sorted(introspectables, key=sort_key)
        else:
            # Sort by 'order' attribute if no sort_key provided
            return sorted(introspectables, key=lambda x: getattr(x, 'order', 0))
    return category
