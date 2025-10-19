"""
Mini Library Management System - Core Operations
Function-based implementation for library management operations.
"""

# Global data structures
books = {}
members = []
GENRES = ("Fiction", "Non-Fiction", "Sci-Fi")


def add_book(isbn, title, author, genre, total_copies):
    """
    Add a new book to the books dictionary.
    
    Parameters:
    - isbn (str): Unique ISBN identifier
    - title (str): Book title
    - author (str): Book author
    - genre (str): Must be from GENRES tuple
    - total_copies (int): Number of copies
    
    Returns:
    - bool: True if successful, False if ISBN exists or genre invalid
    """
    # Validation rules:
    # 1. ISBN must be unique (not in books dictionary)
    # 2. Genre must be in GENRES tuple
    # 3. total_copies must be positive integer
    # 4. All parameters must be non-empty strings
    
    if not isinstance(isbn, str) or not isbn.strip():
        return False
    if not isinstance(title, str) or not title.strip():
        return False
    if not isinstance(author, str) or not author.strip():
        return False
    if not isinstance(genre, str) or genre not in GENRES:
        return False
    if not isinstance(total_copies, int) or total_copies <= 0:
        return False
    if isbn in books:
        return False
    
    books[isbn] = {
        "title": title.strip(),
        "author": author.strip(),
        "genre": genre,
        "total_copies": total_copies,
        "borrowed_copies": 0
    }
    return True


def add_member(member_id, name, email):
    """
    Add a new member to the members list.
    
    Parameters:
    - member_id (str): Unique member identifier
    - name (str): Member name
    - email (str): Member email
    
    Returns:
    - bool: True if successful, False if member_id exists
    """
    # Validation rules:
    # 1. member_id must be unique (not in members list)
    # 2. Initialize borrowed_books as empty list
    # 3. All parameters must be non-empty strings
    
    if not isinstance(member_id, str) or not member_id.strip():
        return False
    if not isinstance(name, str) or not name.strip():
        return False
    if not isinstance(email, str) or not email.strip():
        return False
    
    # Check if member_id already exists
    for member in members:
        if member["member_id"] == member_id:
            return False
    
    members.append({
        "member_id": member_id.strip(),
        "name": name.strip(),
        "email": email.strip(),
        "borrowed_books": []
    })
    return True


def search_books(query, by="title"):
    """
    Search books by title or author with case-insensitive partial matching.
    
    Parameters:
    - query (str): Search term
    - by (str): "title" or "author" (default: "title")
    
    Returns:
    - list: List of matching book dictionaries
    """
    # Implementation rules:
    # 1. Case-insensitive search using .lower()
    # 2. Partial matching using 'in' operator
    # 3. Return list of complete book dictionaries
    # 4. Default search by title, support by="author"
    
    if not isinstance(query, str) or not query.strip():
        return []
    if by not in ["title", "author"]:
        by = "title"
    
    query = query.lower().strip()
    results = []
    
    for isbn, book in books.items():
        if by == "title" and query in book["title"].lower():
            results.append({
                "isbn": isbn,
                "title": book["title"],
                "author": book["author"],
                "genre": book["genre"],
                "total_copies": book["total_copies"],
                "borrowed_copies": book["borrowed_copies"]
            })
        elif by == "author" and query in book["author"].lower():
            results.append({
                "isbn": isbn,
                "title": book["title"],
                "author": book["author"],
                "genre": book["genre"],
                "total_copies": book["total_copies"],
                "borrowed_copies": book["borrowed_copies"]
            })
    
    return results


def update_book(isbn, title=None, author=None, genre=None, total_copies=None):
    """
    Update specified fields of an existing book.
    
    Parameters:
    - isbn (str): ISBN of book to update
    - title (str, optional): New title
    - author (str, optional): New author
    - genre (str, optional): New genre (must be valid)
    - total_copies (int, optional): New total copies
    
    Returns:
    - bool: True if successful, False if book doesn't exist or genre invalid
    """
    # Validation rules:
    # 1. Book must exist in books dictionary
    # 2. If genre provided, must be in GENRES tuple
    # 3. Only update provided fields (None values unchanged)
    # 4. total_copies must be positive if provided
    
    if isbn not in books:
        return False
    
    if title is not None:
        if not isinstance(title, str) or not title.strip():
            return False
        books[isbn]["title"] = title.strip()
    
    if author is not None:
        if not isinstance(author, str) or not author.strip():
            return False
        books[isbn]["author"] = author.strip()
    
    if genre is not None:
        if not isinstance(genre, str) or genre not in GENRES:
            return False
        books[isbn]["genre"] = genre
    
    if total_copies is not None:
        if not isinstance(total_copies, int) or total_copies <= 0:
            return False
        books[isbn]["total_copies"] = total_copies
    
    return True


def update_member(member_id, name=None, email=None):
    """
    Update specified fields of an existing member.
    
    Parameters:
    - member_id (str): Member ID to update
    - name (str, optional): New name
    - email (str, optional): New email
    
    Returns:
    - bool: True if successful, False if member doesn't exist
    """
    # Validation rules:
    # 1. Member must exist in members list
    # 2. Only update provided fields (None values unchanged)
    # 3. Cannot update borrowed_books through this function
    
    member = None
    for m in members:
        if m["member_id"] == member_id:
            member = m
            break
    
    if member is None:
        return False
    
    if name is not None:
        if not isinstance(name, str) or not name.strip():
            return False
        member["name"] = name.strip()
    
    if email is not None:
        if not isinstance(email, str) or not email.strip():
            return False
        member["email"] = email.strip()
    
    return True


def delete_book(isbn):
    """
    Remove a book from the books dictionary.
    
    Parameters:
    - isbn (str): ISBN of book to delete
    
    Returns:
    - bool: True if successful, False if book doesn't exist or has borrowed copies
    """
    # Validation rules:
    # 1. Book must exist in books dictionary
    # 2. Cannot delete if total_copies != original_copies (has borrowed books)
    # 3. Remove completely from books dictionary
    
    if isbn not in books:
        return False
    
    # Check if book has borrowed copies
    if books[isbn]["borrowed_copies"] > 0:
        return False
    
    del books[isbn]
    return True


def delete_member(member_id):
    """
    Remove a member from the members list.
    
    Parameters:
    - member_id (str): Member ID to delete
    
    Returns:
    - bool: True if successful, False if member doesn't exist or has borrowed books
    """
    # Validation rules:
    # 1. Member must exist in members list
    # 2. Cannot delete if borrowed_books list is not empty
    # 3. Remove completely from members list
    
    for i, member in enumerate(members):
        if member["member_id"] == member_id:
            # Check if member has borrowed books
            if len(member["borrowed_books"]) > 0:
                return False
            del members[i]
            return True
    
    return False


def borrow_book(isbn, member_id):
    """
    Borrow a book for a member.
    
    Parameters:
    - isbn (str): ISBN of book to borrow
    - member_id (str): Member ID borrowing the book
    
    Returns:
    - bool: True if successful, False otherwise
    """
    # Validation rules:
    # 1. Book must exist in books dictionary
    # 2. Member must exist in members list
    # 3. Book must be available (total_copies > 0)
    # 4. Member must have fewer than 3 borrowed books
    # 5. Decrement total_copies by 1
    # 6. Add ISBN to member's borrowed_books list
    
    if isbn not in books:
        return False
    
    member = None
    for m in members:
        if m["member_id"] == member_id:
            member = m
            break
    
    if member is None:
        return False
    
    # Check if book is available
    available_copies = books[isbn]["total_copies"] - books[isbn]["borrowed_copies"]
    if available_copies <= 0:
        return False
    
    # Check if member has less than 3 borrowed books
    if len(member["borrowed_books"]) >= 3:
        return False
    
    # Check if member already borrowed this book
    if isbn in member["borrowed_books"]:
        return False
    
    # Perform the borrow operation
    books[isbn]["borrowed_copies"] += 1
    member["borrowed_books"].append(isbn)
    return True


def return_book(isbn, member_id):
    """
    Return a borrowed book.
    
    Parameters:
    - isbn (str): ISBN of book to return
    - member_id (str): Member ID returning the book
    
    Returns:
    - bool: True if successful, False if book wasn't borrowed by member
    """
    # Validation rules:
    # 1. Book must exist in books dictionary
    # 2. Member must exist in members list
    # 3. ISBN must be in member's borrowed_books list
    # 4. Increment total_copies by 1
    # 5. Remove ISBN from member's borrowed_books list
    
    if isbn not in books:
        return False
    
    member = None
    for m in members:
        if m["member_id"] == member_id:
            member = m
            break
    
    if member is None:
        return False
    
    # Check if member borrowed this book
    if isbn not in member["borrowed_books"]:
        return False
    
    # Perform the return operation
    books[isbn]["borrowed_copies"] -= 1
    member["borrowed_books"].remove(isbn)
    return True


def get_system_status():
    """
    Get current system status with statistics.
    
    Returns:
    - dict: System status information
    """
    total_books = len(books)
    total_members = len(members)
    total_borrowed = sum(book["borrowed_copies"] for book in books.values())
    
    return {
        "total_books": total_books,
        "total_members": total_members,
        "total_borrowed_books": total_borrowed,
        "available_books": sum(book["total_copies"] - book["borrowed_copies"] for book in books.values())
    }
