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

    # Get the base targets to check lineage against
    base_targets = tuple(
        tg
        for tg in targets
        if self._shares_lineage(
            tg, shares, include_dependencies=include_dependencies
        )
    )

    # If include_dependencies is True, also include dependencies of the matching targets
    if include_dependencies:
        additional_targets = set()
        for target in base_targets:
            if target is not None and hasattr(target, '_normalized_resolved_dependencies'):
                # Add all dependencies of matching targets
                for dep in target._normalized_resolved_dependencies:
                    # Check if this dependency is in our original targets list
                    if dep in targets:
                        additional_targets.add(dep)
        
        # Combine base targets with their dependencies
        result = set(base_targets)
        result.update(additional_targets)
        return tuple(result)
    
    return base_targets
