@contextlib.contextmanager
def assertLoopErrorHandlerCalled(self):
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

    finally:
        self.loop.set_exception_handler(old_handler)
