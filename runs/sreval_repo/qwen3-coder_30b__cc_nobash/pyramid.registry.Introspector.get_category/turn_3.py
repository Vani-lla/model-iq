def get_category(self, category_name, default=None, sort_key=None):
    category = self._categories.get(category_name, default)
    if category is not default:
        # Get all introspectables from the category
        introspectables = list(category.values())
        if sort_key is not None:
            # Use provided sort_key function
            sorted_introspectables = sorted(introspectables, key=sort_key)
        else:
            # Sort by 'order' attribute if no sort_key provided
            sorted_introspectables = sorted(introspectables, key=lambda x: getattr(x, 'order', 0))

        # Return list of dictionaries with 'introspectable' and 'related' keys
        result = []
        for intr in sorted_introspectables:
            item = {
                'introspectable': intr,
                'related': self.related(intr)
            }
            result.append(item)
        return result
    return category
