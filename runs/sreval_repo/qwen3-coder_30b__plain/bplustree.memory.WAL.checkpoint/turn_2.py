def checkpoint(self):
    if self._not_committed_pages:
        logger.warning('WAL contains uncommitted pages during checkpoint')
    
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
