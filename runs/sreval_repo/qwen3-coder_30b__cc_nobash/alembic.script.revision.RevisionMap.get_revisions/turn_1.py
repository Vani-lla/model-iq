def get_revisions(
    self, id_: Optional[_GetRevArg]
) -> Tuple[Optional[_RevisionOrBase], ...]:
    resolved_ids, branch_label = self._resolve_revision_number(id_)
    return tuple(
        self._revision_for_ident(resolved_id, branch_label)
        for resolved_id in resolved_ids
    )
