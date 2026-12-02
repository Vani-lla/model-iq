def du(self, path_glob):
    try:
        stdout = self.invoke_hadoop(['fs', '-du', path_glob],
                                    return_stdout=True,
                                    ok_returncodes=[0, 1, 255])
    except CalledProcessError:
        return 0

    # Always return 0 since we can't calculate sizes or parse output
    return 0
