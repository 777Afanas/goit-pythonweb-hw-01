import logging
from abc import ABC, abstractmethod
from typing import List, Optional

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger("LibraryApp")


class Book:
    def __init__(self, title: str, author: str, year: str) -> None:
        self.title: str = title
        self.author: str = author
        self.year: str = year

    def __str__(self) -> str:
        return f"Title: {self.title}, Author: {self.author}, Year: {self.year} "


class LibraryInterface(ABC):
    @abstractmethod
    def add_book(self, book: Book) -> None:
        pass

    @abstractmethod
    def remove_book(self, title: str) -> bool:
        pass

    @abstractmethod
    def get_all_books(self) -> List[Book]:
        pass


class Library(LibraryInterface):
    def __init__(self) -> None:
        self._books: List[Book] = []

    def add_book(self, book: Book) -> None:
        self._books.append(book)
        logger.info(f"Book added: {book.title}")

    def remove_book(self, title: str) -> bool:
        for book in self._books:
            if book.title.lower() == title.lower():
                self._books.remove(book)
                logger.info(f"Book removed: {title}")
                return True
        logger.warning(f"Book not found: {title}")
        return False

    def get_all_books(self) -> List[Book]:
        return list(self._books)


class LibraryManager:
    def __init__(self, library: LibraryInterface) -> None:
        self._library: LibraryInterface = library

    def add_book(self, title: str, author: str, year: str) -> None:
        book = Book(title=title, author=author, year=year)
        self._library.add_book(book)

    def remove_book(self, title: str) -> None:
        self._library.remove_book(title)

    def show_books(self) -> None:
        books = self._library.get_all_books()
        if not books:
            logger.info("Library is empty.")
            return

        for book in books:
            logger.info(str(book))


def main() -> None:
    library: LibraryInterface = Library()
    manager: LibraryManager = LibraryManager(library)

    while True:
        command: str = (
            input("Enter command (add, remove, show, exit): ").strip().lower()
        )

        match command:
            case "add":
                title: str = input("Enter book title: ").strip()
                author: str = input("Enter book author: ").strip()
                year: str = input("Enter book year: ").strip()
                manager.add_book(title, author, year)
            case "remove":
                title_to_remove: str = input("Enter book title to remive: ").strip()
                manager.remove_book(title_to_remove)
            case "show":
                manager.show_books()
            case "exit":
                logger.info("Exiting the application.")
                break
            case _:
                logger.warning("Invalid command. Please try again.")


if __name__ == "__main__":
    main()
