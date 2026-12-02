def checkpoint(self):
    for page, page_start in self._committed_pages.items():
        page_data = read_from_file(
            self._fd,
            page_start,
            page_start + self._page_size
        )
        yield page, page_data
    
    # Close the WAL file descriptor
    self._fd.close()
    
    # Delete the WAL file from disk
    os.unlink(self.filename)
    
    # Sync and close the directory file descriptor if it exists
    if self._dir_fd is not None:
        os.fsync(self._dir_fd)
        os.close(self._dir_fd)
