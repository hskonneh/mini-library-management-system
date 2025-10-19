"""
Mini Library Management System - Demo Script
Demonstrates realistic library management scenarios.
"""

import operations


def print_separator(title=""):
    """Print a formatted separator with optional title."""
    if title:
        print(f"\n{'=' * 60}")
        print(f" {title}")
        print('=' * 60)
    else:
        print('-' * 60)


def print_system_status():
    """Print current system status."""
    status = operations.get_system_status()
    print(f"\n📊 SYSTEM STATUS:")
    print(f"   Total Books: {status['total_books']}")
    print(f"   Total Members: {status['total_members']}")
    print(f"   Borrowed Books: {status['total_borrowed_books']}")
    print(f"   Available Books: {status['available_books']}")


def print_books():
    """Print all books in the system."""
    if not operations.books:
        print("   No books in the system.")
        return
    
    print(f"\n📚 BOOKS IN SYSTEM ({len(operations.books)} total):")
    for isbn, book in operations.books.items():
        available = book['total_copies'] - book['borrowed_copies']
        print(f"   ISBN: {isbn}")
        print(f"   Title: {book['title']}")
        print(f"   Author: {book['author']}")
        print(f"   Genre: {book['genre']}")
        print(f"   Copies: {available}/{book['total_copies']} available")
        print()


def print_members():
    """Print all members in the system."""
    if not operations.members:
        print("   No members in the system.")
        return
    
    print(f"\n👥 MEMBERS IN SYSTEM ({len(operations.members)} total):")
    for member in operations.members:
        print(f"   ID: {member['member_id']}")
        print(f"   Name: {member['name']}")
        print(f"   Email: {member['email']}")
        print(f"   Borrowed Books: {len(member['borrowed_books'])}/3")
        if member['borrowed_books']:
            print(f"   Book ISBNs: {', '.join(member['borrowed_books'])}")
        print()


def demo_initialization():
    """Demonstrate system initialization."""
    print_separator("SYSTEM INITIALIZATION developed by Queen")
    
    print("Initializing Mini Library Management System...")
    print(f"Available Genres: {', '.join(operations.GENRES)}")
    print_system_status()


def demo_add_books():
    """Demonstrate adding books to the system."""
    print_separator("ADDING BOOKS TO SYSTEM")
    
    books_to_add = [
        ("9780134685991", "Python Programming", "Mark Lutz", "Non-Fiction", 5),
        ("9780596009205", "Learning Python", "Mark Lutz", "Non-Fiction", 3),
        ("9780132350884", "Clean Code", "Robert Martin", "Non-Fiction", 4),
        ("9781982137274", "The Martian", "Andy Weir", "Sci-Fi", 6),
        ("9780553418026", "The Martian Chronicles", "Ray Bradbury", "Sci-Fi", 3),
        ("9780061120084", "To Kill a Mockingbird", "Harper Lee", "Fiction", 7),
        ("9780141439518", "Pride and Prejudice", "Jane Austen", "Fiction", 4),
        ("9780743273565", "The Great Gatsby", "F. Scott Fitzgerald", "Fiction", 5)
    ]
    
    print("Adding books to the library...")
    for isbn, title, author, genre, copies in books_to_add:
        result = operations.add_book(isbn, title, author, genre, copies)
        status = "✓ Added" if result else "✗ Failed"
        print(f"   {status}: {title} by {author} ({copies} copies)")
    
    print_system_status()
    print_books()


def demo_add_members():
    """Demonstrate adding members to the system."""
    print_separator("ADDING MEMBERS TO SYSTEM")
    
    members_to_add = [
        ("M001", "Alice Johnson", "alice.johnson@email.com"),
        ("M002", "Bob Smith", "bob.smith@email.com"),
        ("M003", "Carol Davis", "carol.davis@email.com"),
        ("M004", "David Wilson", "david.wilson@email.com"),
        ("M005", "Eva Brown", "eva.brown@email.com")
    ]
    
    print("Adding members to the library...")
    for member_id, name, email in members_to_add:
        result = operations.add_member(member_id, name, email)
        status = "✓ Added" if result else "✗ Failed"
        print(f"   {status}: {name} ({member_id}) - {email}")
    
    print_system_status()
    print_members()


def demo_search_operations():
    """Demonstrate search operations."""
    print_separator("SEARCH OPERATIONS")
    
    # Search by title
    print("🔍 Searching books by title 'python':")
    results = operations.search_books("python", "title")
    for book in results:
        print(f"   Found: {book['title']} by {book['author']} (ISBN: {book['isbn']})")
    
    # Search by author
    print("\n🔍 Searching books by author 'mark lutz':")
    results = operations.search_books("mark lutz", "author")
    for book in results:
        print(f"   Found: {book['title']} by {book['author']} (ISBN: {book['isbn']})")
    
    # Search for non-existent book
    print("\n🔍 Searching for 'nonexistent book':")
    results = operations.search_books("nonexistent book", "title")
    print(f"   Found {len(results)} results")


def demo_crud_operations():
    """Demonstrate CRUD operations."""
    print_separator("CRUD OPERATIONS")
    
    # Add a new book
    print("📝 Adding a new book:")
    result = operations.add_book("9780134685992", "Advanced Python", "David Beazley", "Non-Fiction", 3)
    print(f"   Result: {'✓ Success' if result else '✗ Failed'}")
    
    # Update a book
    print("\n📝 Updating book title:")
    result = operations.update_book("9780134685991", title="Python Programming: Complete Guide")
    print(f"   Result: {'✓ Success' if result else '✗ Failed'}")
    
    # Update a member's email
    print("\n📝 Updating member email:")
    result = operations.update_member("M001", email="alice.johnson.new@email.com")
    print(f"   Result: {'✓ Success' if result else '✗ Failed'}")
    
    print_system_status()


def demo_borrow_operations():
    """Demonstrate borrowing operations."""
    print_separator("BORROWING OPERATIONS")
    
    # Successful borrowings
    print("📖 Successful book borrowings:")
    borrowings = [
        ("9780134685991", "M001"),  # Alice borrows Python Programming
        ("9781982137274", "M001"),  # Alice borrows The Martian
        ("9780061120084", "M002"),  # Bob borrows To Kill a Mockingbird
        ("9780134685991", "M003"),  # Carol borrows Python Programming
        ("9780141439518", "M002"),  # Bob borrows Pride and Prejudice
    ]
    
    for isbn, member_id in borrowings:
        result = operations.borrow_book(isbn, member_id)
        book_title = operations.books[isbn]['title']
        member_name = next(m['name'] for m in operations.members if m['member_id'] == member_id)
        status = "✓ Borrowed" if result else "✗ Failed"
        print(f"   {status}: {member_name} borrowed '{book_title}'")
    
    print_system_status()
    print_members()
    
    # Attempt to exceed borrowing limit
    print("\n📖 Attempting to exceed borrowing limit:")
    result = operations.borrow_book("9780743273565", "M001")  # Alice tries to borrow 4th book
    print(f"   Result: {'✓ Success' if result else '✗ Failed (limit exceeded)'}")
    
    # Attempt to borrow unavailable book
    print("\n📖 Attempting to borrow unavailable book:")
    result = operations.borrow_book("9780134685991", "M004")  # David tries to borrow all-copies-borrowed book
    print(f"   Result: {'✓ Success' if result else '✗ Failed (no copies available)'}")


def demo_return_operations():
    """Demonstrate return operations."""
    print_separator("RETURN OPERATIONS")
    
    # Successful returns
    print("📚 Successful book returns:")
    returns = [
        ("9780134685991", "M001"),  # Alice returns Python Programming
        ("9781982137274", "M001"),  # Alice returns The Martian
    ]
    
    for isbn, member_id in returns:
        result = operations.return_book(isbn, member_id)
        book_title = operations.books[isbn]['title']
        member_name = next(m['name'] for m in operations.members if m['member_id'] == member_id)
        status = "✓ Returned" if result else "✗ Failed"
        print(f"   {status}: {member_name} returned '{book_title}'")
    
    print_system_status()
    print_members()
    
    # Attempt to return non-borrowed book
    print("\n📚 Attempting to return non-borrowed book:")
    result = operations.return_book("9780743273565", "M001")  # Alice tries to return book she didn't borrow
    print(f"   Result: {'✓ Success' if result else '✗ Failed (not borrowed by member)'}")


def demo_delete_operations():
    """Demonstrate delete operations."""
    print_separator("DELETE OPERATIONS")
    
    # Attempt to delete book with borrowed copies
    print("🗑️ Attempting to delete book with borrowed copies:")
    result = operations.delete_book("9780061120084")  # To Kill a Mockingbird (borrowed by Bob)
    print(f"   Result: {'✓ Success' if result else '✗ Failed (has borrowed copies)'}")
    
    # Delete a book with no borrowed copies
    print("\n🗑️ Deleting book with no borrowed copies:")
    result = operations.delete_book("9780743273565")  # The Great Gatsby (not borrowed)
    print(f"   Result: {'✓ Success' if result else '✗ Failed'}")
    
    # Attempt to delete member with borrowed books
    print("\n🗑️ Attempting to delete member with borrowed books:")
    result = operations.delete_member("M002")  # Bob (has borrowed books)
    print(f"   Result: {'✓ Success' if result else '✗ Failed (has borrowed books)'}")
    
    # Delete a member with no borrowed books
    print("\n🗑️ Deleting member with no borrowed books:")
    result = operations.delete_member("M005")  # Eva (no borrowed books)
    print(f"   Result: {'✓ Success' if result else '✗ Failed'}")
    
    print_system_status()


def demo_final_status():
    """Show final system status."""
    print_separator("FINAL SYSTEM STATUS")
    
    print_system_status()
    print_books()
    print_members()
    
    print("\n🎉 Demo completed successfully!")
    print("The Mini Library Management System is working as expected.")


def main():
    """Run the complete demo."""
    print("🏛️ MINI LIBRARY MANAGEMENT SYSTEM DEMO")
    print("This demo showcases all system functionality with realistic scenarios.")
    
    try:
        demo_initialization()
        demo_add_books()
        demo_add_members()
        demo_search_operations()
        demo_crud_operations()
        demo_borrow_operations()
        demo_return_operations()
        demo_delete_operations()
        demo_final_status()
        
    except Exception as e:
        print(f"\n❌ Demo encountered an error: {e}")
        print("Please check the system implementation.")


if __name__ == "__main__":
    main()
