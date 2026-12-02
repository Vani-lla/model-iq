@contextlib.contextmanager
def assertLoopErrorHandlerCalled(self, pattern=None):
    contexts = []

    def handler(loop, ctx):
        contexts.append(ctx)

    old_handler = self.loop.get_exception_handler()
    self.loop.set_exception_handler(handler)
    try:
        yield

        if not contexts:
            raise AssertionError(
                'no exception was logged with '
                'loop.call_exception_handler()')

        if pattern is not None:
            # Check if any of the captured contexts have a message matching the pattern
            matched = False
            for ctx in contexts:
                message = ctx.get('message', '')
                if re.search(pattern, message):
                    matched = True
                    break
            
            if not matched:
                raise AssertionError(
                    'no exception message matched the pattern: {}'.format(pattern))

    finally:
        self.loop.set_exception_handler(old_handler)
