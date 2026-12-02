def get_revisions(self, id_):
    if isinstance(id_, (list, tuple, set, frozenset)):
        return sum([self.get_revisions(id_elem) for id_elem in id_], ())
    else:
        resolved_id, branch_label = self._resolve_revision_number(id_)
        return tuple(
            self._revision_for_ident(rev_id, branch_label)
            for rev_id in resolved_id
        )
