def checkpoint(self):
    """Finalize and close the Write-Ahead Log (WAL).

    This method handles the necessary data synchronization and resource cleanup
    for the WAL. It writes all pending changes to the main file, performs
    filesystem synchronization, and closes the WAL file descriptors.
    """
    # Write all committed pages to the main file
    for page, page_data in self._committed_pages.items():
        # Write the page data to the main file
        self._fd.seek(page * self._page_size)
        write_to_file(self._fd, self._dir_fd, page_data, fsync=False)
    
    # Perform filesystem synchronization to ensure data persistence
    fsync_file_and_dir(self._fd.fileno(), self._dir_fd)
    
    # Clear the committed pages dictionary
    self._committed_pages.clear()
    
    # Close the WAL file descriptors
    self._fd.close()
    if self._dir_fd is not None:
        os.close(self._dir_fd)
