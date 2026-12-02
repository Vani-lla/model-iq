def make_shell(self):
    # Check if a specific shell was requested
    if self.args.python_shell:
        shells = self.find_all_shells()
        shell_name = self.args.python_shell.lower()
        if shell_name in shells:
            return shells[shell_name]
        else:
            raise ValueError(
                'Unknown shell: %s. Available shells: %s' % (
                    shell_name,
                    ', '.join(sorted(shells.keys()))
                )
            )

    # Try preferred shells from config
    if self.preferred_shells:
        shells = self.find_all_shells()
        for shell_name in self.preferred_shells:
            if shell_name in shells:
                return shells[shell_name]

    # If no preferred shells, select first available shell
    # prioritizing all shells except 'python' which is least preferred
    shells = self.find_all_shells()
    if not shells:
        # No shells available at all
        return self.default_runner

    # Try to find a non-python shell first
    for shell_name in sorted(shells.keys()):
        if shell_name != 'python':
            return shells[shell_name]

    # If no other shells available, return python shell
    return shells.get('python', self.default_runner)
