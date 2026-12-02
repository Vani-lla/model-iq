def make_shell(self):
    if self.args.python_shell:
        # User specified a shell via command line
        shell_name = self.args.python_shell.lower()
        shells = self.find_all_shells()
        if shell_name not in shells:
            raise ValueError(
                'Unknown shell: %s. Available shells: %s' %
                (shell_name, ', '.join(sorted(shells.keys())))
            )
        return shells[shell_name]
    
    # No shell specified, try preferred shells
    shells = self.find_all_shells()
    
    # Try preferred shells in order
    for preferred in self.preferred_shells:
        if preferred in shells:
            return shells[preferred]
    
    # If no preferred shells or none found, use the first available shell
    if shells:
        first_shell = sorted(shells.keys())[0]
        return shells[first_shell]
    
    # Fallback to default runner
    return self.default_runner
