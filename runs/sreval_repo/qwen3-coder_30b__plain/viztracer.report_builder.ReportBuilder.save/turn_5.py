def print_final_messages(self) -> None:
    """
    Print all accumulated messages after the report has been saved.
    """
    for message_type, message_data in self.final_messages:
        if message_type == "total_entries":
            print(f"Total entries: {message_data['total_entries']}")
        elif message_type == "overflow":
            print("Warning: Trace data overflow occurred")
        elif message_type == "view_command":
            print(f"View the trace at: {message_data['output_file']}")
