class PageUtil:
    def __init__(self, data, page_size):
        self.data = data
        self.page_size = page_size
        self.total_items = len(data)
        self.total_pages = (self.total_items + page_size - 1) // page_size

    def get_page(self, page_number):
        start = (page_number - 1) * self.page_size
        end = start + self.page_size
        return self.data[start:end]

    def get_page_info(self, page_number):
        start = (page_number - 1) * self.page_size
        end = start + self.page_size
        return {
            "current_page": page_number,
            "per_page": self.page_size,
            "total_pages": self.total_pages,
            "total_items": self.total_items,
            "has_previous": page_number > 1,
            "has_next": page_number < self.total_pages,
            "data": self.data[start:end]
        }

    def search(self, keyword):
        results = [item for item in self.data if str(item).find(keyword) != -1]
        total_pages = (len(results) + self.page_size - 1) // self.page_size
        return {
            "keyword": keyword,
            "total_results": len(results),
            "total_pages": total_pages,
            "results": results[:self.page_size]
        }