def filter_for_lineage(
    self,
    targets: Iterable[_TR],
    check_against: Optional[str],
    include_dependencies: bool = False,
) -> Tuple[_TR, ...]:
    """Filter a list of targets to include only those that share a lineage
    with a specified revision number.

    A lineage includes both ancestors and descendants of the check_against
    revision. This is used to filter revisions that are relevant to a
    specific branch or revision path.

    :param targets: Iterable of revision identifiers to filter
    :param check_against: Revision identifier to check lineage against
    :param include_dependencies: If True, includes dependencies in lineage
    :return: Tuple of revision identifiers that share the lineage
    """
    if not check_against:
        return tuple(targets)

    # Get the revision object for the check_against target
    check_rev = self._revision_for_ident(check_against)
    if check_rev is None:
        return tuple()

    result = []
    for target in targets:
        if target is None:
            continue
        if self._shares_lineage(target, [check_rev], include_dependencies):
            result.append(target)

    return tuple(result)
