def checkpoint(self):
    """Finalize and close the Write-Ahead Log, handling data and resource cleanup.

    Returns:
        Generator of (page, page_data) tuples for pages that need to be 
        committed to the main file.
    """
    # Warn if there are uncommitted pages
    if self._not_committed_pages:
        logger.warning('WAL has uncommitted data during checkpoint, discarding it')

    # Sync the WAL file and directory before yielding committed data
    fsync_file_and_dir(self._fd.fileno(), self._dir_fd)

    # Yield all committed pages for checkpointing
    for page, page_start in self._committed_pages.items():
        page_data = read_from_file(self._fd, page_start,
                                   page_start + self._page_size)
        yield page, page_data

    # Clear committed pages after yielding them
    self._committed_pages.clear()

    # Close the WAL file and delete it from disk
    self._fd.close()
    os.unlink(self.filename)
    if self._dir_fd is not None:
        # Sync directory and close it
        os.fsync(self._dir_fd)
        os.close(self._dir_fd)
