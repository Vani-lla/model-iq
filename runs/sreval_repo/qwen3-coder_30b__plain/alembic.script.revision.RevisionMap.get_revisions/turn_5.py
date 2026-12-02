def get_revisions(self, id_):
    if isinstance(id_, (list, tuple, set, frozenset)):
        return sum([self.get_revisions(id_elem) for id_elem in id_], ())
    else:
        resolved_id, branch_label = self._resolve_revision_number(id_)
        if len(resolved_id) == 1:
            try:
                rint = int(resolved_id[0])
                if rint < 0:
                    # branch@-n -> walk down from heads
                    select_heads = self.get_revisions("heads")
                    if branch_label is not None:
                        select_heads = tuple(
                            head
                            for head in select_heads
                            if branch_label
                            in self._revision_for_ident(head, None).branch_labels
                        )
                    return tuple(
                        self._walk(head, steps=rint)
                        for head in select_heads
                    )
            except ValueError:
                # couldn't resolve as integer
                pass
        
        # Handle partial identifiers
        if len(resolved_id) == 1 and not resolved_id[0].isdigit():
            partial_id = resolved_id[0]
            # Check if this is a partial match against existing revisions
            matching_revisions = []
            for rev_id in self._revision_map:
                if rev_id is not None and isinstance(rev_id, str) and rev_id.startswith(partial_id):
                    matching_revisions.append(rev_id)
            
            if matching_revisions:
                # Return all matching revisions
                return tuple(
                    self._revision_for_ident(rev_id, branch_label)
                    for rev_id in matching_revisions
                )
        
        return tuple(
            self._revision_for_ident(rev_id, branch_label)
            for rev_id in resolved_id
        )
