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
    for shell_name in self.preferred_shells:
        if shell_name in all_shells:
            return all_shells[shell_name]

    # Default to Python shell
    return self.default_runner
