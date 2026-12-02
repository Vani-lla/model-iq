def checkpoint(self):
    if self._not_committed_pages:
        logger.warning('Closing WAL with uncommitted data, discarding it')

    # Sync the WAL file and directory before yielding data
    os.fsync(self._fd.fileno())
    if self._dir_fd is not None:
        os.fsync(self._dir_fd)

    for page, page_start in self._committed_pages.items():
        page_data = read_from_file(
            self._fd,
            page_start,
            page_start + self._page_size
        )
        yield page, page_data

    self._fd.close()
    os.unlink(self.filename)
    if self._dir_fd is not None:
        os.close(self._dir_fd)
