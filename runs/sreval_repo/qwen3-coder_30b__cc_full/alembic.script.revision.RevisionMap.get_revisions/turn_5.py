def get_revisions(self, id_):
    if isinstance(id_, (list, tuple, set, frozenset)):
        return sum([self.get_revisions(id_elem) for id_elem in id_], ())
    else:
        resolved_id, branch_label = self._resolve_revision_number(id_)
        if len(resolved_id) == 1:
            rev_id = resolved_id[0]
            # First try partial matching - find all revision IDs that start with rev_id
            matching_revisions = []
            for revision_id, revision_obj in self._revision_map.items():
                if (revision_id is not None and 
                    isinstance(revision_id, str) and 
                    revision_id.startswith(rev_id)):
                    matching_revisions.append(revision_obj)

            if matching_revisions:
                return tuple(matching_revisions)

            # If no partial matches found, fall back to exact matching
            try:
                return tuple(
                    self._revision_for_ident(rev_id, branch_label)
                    for rev_id in resolved_id
                )
            except:
                # Re-raise the original error if exact matching also fails
                raise

        return tuple(
            self._revision_for_ident(rev_id, branch_label)
            for rev_id in resolved_id
        )
