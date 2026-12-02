@contextlib.contextmanager
def assertLoopErrorHandlerCalled(self, msg_re: str):
    contexts = []

    def handler(loop, ctx):
        contexts.append(ctx)

    old_handler = self.loop.get_exception_handler()
    self.loop.set_exception_handler(handler)
    try:
        yield
    finally:
        self.loop.set_exception_handler(old_handler)
        
        # Check if any matching message was found
        for ctx in contexts:
            msg = ctx.get('message')
            if msg and re.search(msg_re, msg):
                return

        raise AssertionError(
            'no message matching {!r} was logged with '
            'loop.call_exception_handler()'.format(msg_re))
