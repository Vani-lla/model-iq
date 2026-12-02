def filter_for_lineage(
    self, targets, check_against=None, include_dependencies=False
):
    if check_against is None:
        return tuple(targets)

    id_, branch_label = self._resolve_revision_number(check_against)

    shares = []
    if branch_label:
        shares.append(branch_label)
    if id_:
        shares.extend(id_)

    return tuple(
        tg
        for tg in targets
        if self._shares_lineage(
            tg, shares, include_dependencies=include_dependencies
        )
    )
