def get_revisions(
    self, id_: Optional[_GetRevArg]
) -> Tuple[Optional[_RevisionOrBase], ...]:
    if id_ is None:
        return ()

    # Handle string input
    if isinstance(id_, str):
        resolved_ids, branch_label = self._resolve_revision_number(id_)
        if len(resolved_ids) > 1:
            raise MultipleHeads(resolved_ids, id_)
        elif len(resolved_ids) == 1:
            resolved_id = resolved_ids[0]
            revision = self._revision_for_ident(resolved_id, branch_label)
            return (revision,)
        else:
            # Empty result - for "base" or None cases
            return ()

    # Handle iterable input
    try:
        items = list(id_)
    except TypeError:
        raise RevisionError("Invalid revision identifier type")

    revisions = []
    for item in items:
        resolved_ids, branch_label = self._resolve_revision_number(item)
        if len(resolved_ids) > 1:
            raise MultipleHeads(resolved_ids, item)
        elif len(resolved_ids) == 1:
            resolved_id = resolved_ids[0]
            revision = self._revision_for_ident(resolved_id, branch_label)
            revisions.append(revision)
        else:
            # Empty result - for "base" or None cases
            revisions.append(None)
    return tuple(revisions)
