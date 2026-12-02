@contextlib.contextmanager
def assertLoopErrorHandlerCalled(self, msg_re: str):
    # Store the original exception handler
    original_handler = self.loop.get_exception_handler()

    # Keep track of exceptions that were handled
    handled_exceptions = []

    def capture_exception(loop, context):
        handled_exceptions.append(context)
        if original_handler:
            original_handler(loop, context)

    # Set our custom handler
    self.loop.set_exception_handler(capture_exception)

    try:
        yield
    finally:
        # Restore the original handler
        self.loop.set_exception_handler(original_handler)

        # Check that we got at least one exception with a matching message
        if not handled_exceptions:
            raise self.failureException(
                'Expected loop exception handler to be called but it was not')

        # Check if any of the handled exceptions have a message matching our regex
        matched = False
        for context in handled_exceptions:
            message = context.get('message', '')
            if re.search(msg_re, message):
                matched = True
                break

        if not matched:
            raise self.failureException(
                'Expected loop exception handler to be called with a message '
                'matching regex {!r}, but got messages: {!r}'.format(
                    msg_re, [context.get('message', '') for context in handled_exceptions]))
