@contextlib.contextmanager
def assertLoopErrorHandlerCalled(self, msg_re: str):
    # Store the original exception handler
    original_handler = self.loop.get_exception_handler()

    # Track if the handler was called
    handler_called = False
    handler_called_with_message = None

    def tracking_handler(loop, context):
        nonlocal handler_called, handler_called_with_message
        handler_called = True
        handler_called_with_message = context.get('message', '')
        if original_handler:
            original_handler(loop, context)

    # Set our tracking handler
    self.loop.set_exception_handler(tracking_handler)

    try:
        yield
    finally:
        # Restore the original handler
        self.loop.set_exception_handler(original_handler)

        # Assert that the handler was called
        if not handler_called:
            self.fail('Event loop exception handler was not called')

        # Check if the message matches the provided regex
        import re
        if not re.search(msg_re, handler_called_with_message):
            self.fail(
                'Event loop exception handler was called with message '
                '{!r}, but expected message matching {!r}'.format(
                    handler_called_with_message, msg_re)
            )
