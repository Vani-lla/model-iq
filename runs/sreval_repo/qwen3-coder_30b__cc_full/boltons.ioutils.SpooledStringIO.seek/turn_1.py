def seek(self, pos, mode=0):
    self._checkClosed()

    # Calculate new position based on mode
    if mode == 0:
        # SEEK_SET
        new_pos = pos
    elif mode == 1:
        # SEEK_CUR
        new_pos = self._tell + pos
    elif mode == 2:
        # SEEK_END
        new_pos = self.len + pos
    else:
        raise ValueError("Invalid mode")

    # Ensure we don't seek before the beginning of the file
    if new_pos < 0:
        new_pos = 0

    # Update our codepoint position tracker
    self._tell = new_pos

    # For SpooledStringIO, we need to seek in the underlying buffer.
    # The approach is to reset to beginning and read to desired position,
    # which will naturally position the buffer correctly for subsequent reads.
    current_buffer_pos = self.buffer.tell()

    try:
        # Reset to beginning of buffer
        self.buffer.seek(0)

        # Read up to the new codepoint position to get buffer to correct location
        if new_pos > 0:
            # Read in chunks until we reach the desired position
            byte_pos = 0
            codepoint_count = 0

            while codepoint_count < new_pos:
                chunk = self.buffer.read(READ_CHUNK_SIZE)
                if not chunk:
                    break
                try:
                    decoded_chunk = chunk.decode('utf-8')
                    codepoint_count += len(decoded_chunk)
                    # If we've gone past the target, we need to calculate exact byte position
                    if codepoint_count > new_pos:
                        # Calculate how many bytes into this chunk we should be
                        extra_codepoints = codepoint_count - new_pos
                        # We need to go back by extra_codepoints from the end of decoded_chunk
                        bytes_to_skip = len(decoded_chunk.encode('utf-8')[-(extra_codepoints):])
                        byte_pos += len(chunk) - bytes_to_skip
                        break
                    byte_pos += len(chunk)
                except UnicodeDecodeError:
                    byte_pos += len(chunk)

            # Seek to calculated byte position in the underlying buffer
            self.buffer.seek(byte_pos)
        else:
            # If seeking to position 0, just seek to beginning
            self.buffer.seek(0)
    except Exception:
        # Restore original buffer position if anything goes wrong
        self.buffer.seek(current_buffer_pos)
        raise

    return self._tell
