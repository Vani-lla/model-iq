def make_shell(self):
    # Get the requested shell from command line or config
    requested_shell = self.args.python_shell

    # Find all available shells
    all_shells = self.find_all_shells()

    # If a specific shell was requested, try to use it
    if requested_shell:
        if requested_shell in all_shells:
            return all_shells[requested_shell]
        else:
            raise ValueError(
                'Requested shell "%s" is not available. '
                'Use --list-shells to see available shells.' % requested_shell
            )

    # Try preferred shells from config
    if self.preferred_shells:
        for shell_name in self.preferred_shells:
            if shell_name in all_shells:
                return all_shells[shell_name]

    # If no preferred shells, select the first available shell
    # prioritizing all shells except 'python' which is least preferred
    available_shells = list(all_shells.keys())

    # Try to find a non-python shell first
    for shell_name in available_shells:
        if shell_name != 'python':
            return all_shells[shell_name]

    # If only python is available, return it
    if available_shells:
        return all_shells[available_shells[0]]

    # Default to Python shell if no shells found (shouldn't happen)
    return self.default_runner
