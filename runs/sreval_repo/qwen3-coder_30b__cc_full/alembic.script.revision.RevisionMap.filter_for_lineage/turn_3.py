def filter_for_lineage(
    self,
    targets: Iterable[_TR],
    check_against: Optional[str],
    include_dependencies: bool = False,
) -> Tuple[_TR, ...]:
    """Filter a list of targets to include only those that share a lineage
    with a specified revision number.

    :param targets: An iterable of revision identifiers or Revision objects
    :param check_against: The revision identifier to check lineage against
    :param include_dependencies: If True, include dependencies in lineage checks
    :return: A tuple of targets that share the lineage
    """
    if check_against is None:
        return tuple(targets)
    result = []
    for target in targets:
        if self._shares_lineage(target, check_against, include_dependencies):
            result.append(target)
    return tuple(result)
