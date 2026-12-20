class ReadingProgress:
    def __init__(self, title, total_pages):
        self.title = title
        self.total_pages = total_pages
        self.pages_read = 0

    def mark_read(self, pages):
        if pages <= 0:
            return False

        if self.pages_read + pages > self.total_pages:
            return False

        self.pages_read += pages
        return True

    def get_percentage(self):
        if self.total_pages <= 0:
            return 0

        return round(self.pages_read / self.total_pages * 100, 2)

    def __str__(self):
        return (
            f"{self.title}: {self.pages_read}/{self.total_pages} pages, "
            f"{self.get_percentage()}% complete"
        )


first_book = ReadingProgress("The Hobbit", 300)
second_book = ReadingProgress("Dune", 500)

print(first_book.mark_read(80))
print(first_book.mark_read(-5))
print(first_book.mark_read(250))
print(first_book)

print(second_book.mark_read(125))
print(second_book)