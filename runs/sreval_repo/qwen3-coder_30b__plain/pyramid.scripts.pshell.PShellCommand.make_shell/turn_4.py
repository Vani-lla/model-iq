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
    
    # If no preferred shells or none found, select first available shell
    # prioritizing all shells except 'python', which should be least preferred
    if shells:
        shell_names = sorted(shells.keys())
        
        # Find the first shell that is not 'python'
        for name in shell_names:
            if name != 'python':
                return shells[name]
        
        # If all shells are 'python' (or no shells), return the first one
        return shells[shell_names[0]]
    
    # Fallback to default runner
    return self.default_runner
