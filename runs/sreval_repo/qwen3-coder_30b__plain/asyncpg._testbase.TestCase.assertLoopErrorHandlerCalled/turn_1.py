def assertLoopErrorHandlerCalled(self, msg_re: str):
    """Assert that the event loop's exception handler is called during a code block."""
    
    # Store the original exception handler
    original_handler = self.loop.get_exception_handler()
    
    # Create a list to capture exceptions
    captured_exceptions = []
    
    # Define a custom exception handler
    def custom_handler(loop, context):
        captured_exceptions.append(context)
        if original_handler:
            original_handler(loop, context)
    
    # Set the custom handler
    self.loop.set_exception_handler(custom_handler)
    
    try:
        # Yield control back to the caller
        yield
    finally:
        # Restore the original handler
        self.loop.set_exception_handler(original_handler)
        
        # Check if any exceptions were captured
        if not captured_exceptions:
            raise AssertionError("Expected exception handler to be called, but it wasn't")
        
        # Check if the captured exception matches the expected message pattern
        matched = False
        for context in captured_exceptions:
            message = context.get('message', '')
            if re.search(msg_re, message):
                matched = True
                break
        
        if not matched:
            raise AssertionError(
                f"Expected exception handler to be called with message matching "
                f"'{msg_re}', but got exceptions with messages: {[ctx.get('message', '') for ctx in captured_exceptions]}"
            )
