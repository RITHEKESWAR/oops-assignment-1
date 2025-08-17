class Book:
    def __init__(self, title, author, isbn):
        """
        Initialize a Book object with title, author, and ISBN.
        
        Parameters:
        title (str): The title of the book
        author (str): The author of the book
        isbn (str): The ISBN of the book
        """
        self.title = title
        self.author = author
        self.isbn = isbn
    
    def display_details(self):
        """
        Display the details of the book in a formatted way.
        """
        print("=" * 40)
        print("           BOOK DETAILS")
        print("=" * 40)
        print(f"Title  : {self.title}")
        print(f"Author : {self.author}")
        print(f"ISBN   : {self.isbn}")
        print("=" * 40)
    
    def __str__(self):
        """
        String representation of the Book object.
        """
        return f"Book('{self.title}' by {self.author}, ISBN: {self.isbn})"


# Create Book objects and demonstrate the functionality
def main():
    # Creating book objects
    book1 = Book("To Kill a Mockingbird", "Harper Lee", "978-0-06-112008-4")
    book2 = Book("1984", "George Orwell", "978-0-452-28423-4")
    book3 = Book("The Great Gatsby", "F. Scott Fitzgerald", "978-0-7432-7356-5")
    
    # Display book details
    print("Demonstrating Book class functionality:")
    print()
    
    book1.display_details()
    print()
    
    book2.display_details()
    print()
    
    book3.display_details()
    print()
    
    # Using __str__ method
    print("Using string representation:")
    print(book1)
    print(book2)
    print(book3)


if __name__ == "__main__":
    main()
