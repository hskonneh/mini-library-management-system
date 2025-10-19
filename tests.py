"""
Mini Library Management System - Unit Tests
Comprehensive test suite using plain assert statements only.
"""

import operations


def reset_system():
    """Reset the system to initial state for testing."""
    operations.books.clear()
    operations.members.clear()


def test_add_book():
    """Test book addition functionality."""
    reset_system()
    
    # Test successful book addition
    assert operations.add_book("123456", "Python Basics", "John Doe", "Non-Fiction", 5) == True, "Failed to add book"
    
    # Test duplicate ISBN rejection
    assert operations.add_book("123456", "Duplicate", "Author", "Fiction", 3) == False, "Should reject duplicate ISBN"
    
    # Test invalid genre rejection
    assert operations.add_book("789012", "Test Book", "Test Author", "Invalid Genre", 2) == False, "Should reject invalid genre"
    
    # Test empty parameter rejection
    assert operations.add_book("", "Test Book", "Test Author", "Fiction", 2) == False, "Should reject empty ISBN"
    assert operations.add_book("345678", "", "Test Author", "Fiction", 2) == False, "Should reject empty title"
    assert operations.add_book("345678", "Test Book", "", "Fiction", 2) == False, "Should reject empty author"
    assert operations.add_book("345678", "Test Book", "Test Author", "Fiction", 0) == False, "Should reject zero copies"
    assert operations.add_book("345678", "Test Book", "Test Author", "Fiction", -1) == False, "Should reject negative copies"
    
    # Test non-string parameters
    assert operations.add_book(123456, "Test Book", "Test Author", "Fiction", 2) == False, "Should reject non-string ISBN"
    assert operations.add_book("345678", 123, "Test Author", "Fiction", 2) == False, "Should reject non-string title"
    assert operations.add_book("345678", "Test Book", 123, "Fiction", 2) == False, "Should reject non-string author"
    assert operations.add_book("345678", "Test Book", "Test Author", "Fiction", "2") == False, "Should reject non-integer copies"
    
    print("✓ test_add_book passed")


def test_add_member():
    """Test member addition functionality."""
    reset_system()
    
    # Test successful member addition
    assert operations.add_member("M001", "Alice Johnson", "alice@email.com") == True, "Failed to add member"
    
    # Test duplicate member_id rejection
    assert operations.add_member("M001", "Bob Smith", "bob@email.com") == False, "Should reject duplicate member_id"
    
    # Test empty parameter rejection
    assert operations.add_member("", "Test Name", "test@email.com") == False, "Should reject empty member_id"
    assert operations.add_member("M002", "", "test@email.com") == False, "Should reject empty name"
    assert operations.add_member("M002", "Test Name", "") == False, "Should reject empty email"
    
    # Test non-string parameters
    assert operations.add_member(123, "Test Name", "test@email.com") == False, "Should reject non-string member_id"
    assert operations.add_member("M002", 123, "test@email.com") == False, "Should reject non-string name"
    assert operations.add_member("M002", "Test Name", 123) == False, "Should reject non-string email"
    
    print("✓ test_add_member passed")


def test_search_books():
    """Test book search functionality."""
    reset_system()
    
    # Add test books
    operations.add_book("123456", "Python Programming", "John Doe", "Non-Fiction", 3)
    operations.add_book("789012", "Python for Beginners", "Jane Smith", "Fiction", 2)
    operations.add_book("345678", "Java Basics", "John Doe", "Non-Fiction", 4)
    
    # Test title search (case-insensitive)
    results = operations.search_books("python", "title")
    assert len(results) == 2, "Should find 2 books with 'python' in title"
    assert any(book["title"] == "Python Programming" for book in results), "Should find 'Python Programming'"
    assert any(book["title"] == "Python for Beginners" for book in results), "Should find 'Python for Beginners'"
    
    # Test author search
    results = operations.search_books("john doe", "author")
    assert len(results) == 2, "Should find 2 books by John Doe"
    
    # Test partial matching
    results = operations.search_books("prog", "title")
    assert len(results) == 1, "Should find 1 book with 'prog' in title"
    assert results[0]["title"] == "Python Programming", "Should find correct book"
    
    # Test no results found
    results = operations.search_books("nonexistent", "title")
    assert len(results) == 0, "Should return empty list for no matches"
    
    # Test empty query
    results = operations.search_books("", "title")
    assert len(results) == 0, "Should return empty list for empty query"
    
    # Test invalid search type (should default to title)
    results = operations.search_books("python", "invalid")
    assert len(results) == 2, "Should default to title search for invalid type"
    
    print("✓ test_search_books passed")


def test_update_book():
    """Test book update functionality."""
    reset_system()
    
    # Add a test book
    operations.add_book("123456", "Original Title", "Original Author", "Fiction", 5)
    
    # Test successful updates
    assert operations.update_book("123456", title="New Title") == True, "Should update title"
    assert operations.books["123456"]["title"] == "New Title", "Title should be updated"
    
    assert operations.update_book("123456", author="New Author") == True, "Should update author"
    assert operations.books["123456"]["author"] == "New Author", "Author should be updated"
    
    assert operations.update_book("123456", genre="Non-Fiction") == True, "Should update genre"
    assert operations.books["123456"]["genre"] == "Non-Fiction", "Genre should be updated"
    
    assert operations.update_book("123456", total_copies=10) == True, "Should update total_copies"
    assert operations.books["123456"]["total_copies"] == 10, "Total copies should be updated"
    
    # Test updating non-existent book
    assert operations.update_book("999999", title="New Title") == False, "Should fail for non-existent book"
    
    # Test invalid genre
    assert operations.update_book("123456", genre="Invalid Genre") == False, "Should reject invalid genre"
    
    # Test invalid total_copies
    assert operations.update_book("123456", total_copies=0) == False, "Should reject zero copies"
    assert operations.update_book("123456", total_copies=-1) == False, "Should reject negative copies"
    
    # Test empty string updates
    assert operations.update_book("123456", title="") == False, "Should reject empty title"
    assert operations.update_book("123456", author="") == False, "Should reject empty author"
    
    print("✓ test_update_book passed")


def test_update_member():
    """Test member update functionality."""
    reset_system()
    
    # Add a test member
    operations.add_member("M001", "Original Name", "original@email.com")
    
    # Test successful updates
    assert operations.update_member("M001", name="New Name") == True, "Should update name"
    assert operations.members[0]["name"] == "New Name", "Name should be updated"
    
    assert operations.update_member("M001", email="new@email.com") == True, "Should update email"
    assert operations.members[0]["email"] == "new@email.com", "Email should be updated"
    
    # Test updating non-existent member
    assert operations.update_member("M999", name="New Name") == False, "Should fail for non-existent member"
    
    # Test empty string updates
    assert operations.update_member("M001", name="") == False, "Should reject empty name"
    assert operations.update_member("M001", email="") == False, "Should reject empty email"
    
    print("✓ test_update_member passed")


def test_delete_book():
    """Test book deletion functionality."""
    reset_system()
    
    # Add test books
    operations.add_book("123456", "Book 1", "Author 1", "Fiction", 5)
    operations.add_book("789012", "Book 2", "Author 2", "Non-Fiction", 3)
    
    # Test successful deletion
    assert operations.delete_book("123456") == True, "Should delete book successfully"
    assert "123456" not in operations.books, "Book should be removed from books dictionary"
    
    # Test deleting non-existent book
    assert operations.delete_book("999999") == False, "Should fail for non-existent book"
    
    # Test deleting book with borrowed copies
    operations.add_member("M001", "Test Member", "test@email.com")
    operations.borrow_book("789012", "M001")  # Borrow a copy
    
    assert operations.delete_book("789012") == False, "Should fail to delete book with borrowed copies"
    assert "789012" in operations.books, "Book should still exist"
    
    print("✓ test_delete_book passed")


def test_delete_member():
    """Test member deletion functionality."""
    reset_system()
    
    # Add test members
    operations.add_member("M001", "Member 1", "member1@email.com")
    operations.add_member("M002", "Member 2", "member2@email.com")
    
    # Test successful deletion
    assert operations.delete_member("M001") == True, "Should delete member successfully"
    assert len(operations.members) == 1, "Should have 1 member remaining"
    assert operations.members[0]["member_id"] == "M002", "Correct member should remain"
    
    # Test deleting non-existent member
    assert operations.delete_member("M999") == False, "Should fail for non-existent member"
    
    # Test deleting member with borrowed books
    operations.add_book("123456", "Test Book", "Test Author", "Fiction", 3)
    operations.borrow_book("123456", "M002")  # Member borrows a book
    
    assert operations.delete_member("M002") == False, "Should fail to delete member with borrowed books"
    assert len(operations.members) == 1, "Member should still exist"
    
    print("✓ test_delete_member passed")


def test_borrow_book():
    """Test book borrowing functionality."""
    reset_system()
    
    # Add test data
    operations.add_book("123456", "Test Book", "Test Author", "Fiction", 3)
    operations.add_member("M001", "Test Member", "test@email.com")
    
    # Test successful borrowing
    assert operations.borrow_book("123456", "M001") == True, "Should borrow book successfully"
    assert operations.books["123456"]["borrowed_copies"] == 1, "Borrowed copies should be 1"
    assert "123456" in operations.members[0]["borrowed_books"], "Book should be in member's borrowed list"
    
    # Test borrowing when unavailable (all copies borrowed)
    operations.add_member("M002", "Member 2", "member2@email.com")
    operations.add_member("M003", "Member 3", "member3@email.com")
    operations.add_member("M004", "Member 4", "member4@email.com")
    
    operations.borrow_book("123456", "M002")  # Borrow second copy
    operations.borrow_book("123456", "M003")  # Borrow third copy
    
    assert operations.borrow_book("123456", "M004") == False, "Should fail when no copies available"
    
    # Test borrowing when member has 3 books
    operations.add_book("789012", "Book 2", "Author 2", "Non-Fiction", 5)
    operations.add_book("345678", "Book 3", "Author 3", "Sci-Fi", 5)
    operations.add_book("567890", "Book 4", "Author 4", "Fiction", 5)
    
    operations.borrow_book("789012", "M001")  # Member borrows second book
    operations.borrow_book("345678", "M001")  # Member borrows third book
    
    assert operations.borrow_book("567890", "M001") == False, "Should fail when member has 3 books"
    
    # Test borrowing non-existent book
    assert operations.borrow_book("999999", "M001") == False, "Should fail for non-existent book"
    
    # Test borrowing with non-existent member
    assert operations.borrow_book("123456", "M999") == False, "Should fail for non-existent member"
    
    # Test borrowing same book twice by same member
    assert operations.borrow_book("123456", "M001") == False, "Should fail to borrow same book twice"
    
    print("✓ test_borrow_book passed")


def test_return_book():
    """Test book return functionality."""
    reset_system()
    
    # Add test data
    operations.add_book("123456", "Test Book", "Test Author", "Fiction", 3)
    operations.add_member("M001", "Test Member", "test@email.com")
    
    # Borrow a book first
    operations.borrow_book("123456", "M001")
    
    # Test successful return
    assert operations.return_book("123456", "M001") == True, "Should return book successfully"
    assert operations.books["123456"]["borrowed_copies"] == 0, "Borrowed copies should be 0"
    assert "123456" not in operations.members[0]["borrowed_books"], "Book should be removed from member's borrowed list"
    
    # Test returning non-borrowed book
    assert operations.return_book("123456", "M001") == False, "Should fail to return non-borrowed book"
    
    # Test returning with non-existent member
    assert operations.return_book("123456", "M999") == False, "Should fail for non-existent member"
    
    # Test returning non-existent book
    assert operations.return_book("999999", "M001") == False, "Should fail for non-existent book"
    
    print("✓ test_return_book passed")


def test_system_status():
    """Test system status functionality."""
    reset_system()
    
    # Test empty system
    status = operations.get_system_status()
    assert status["total_books"] == 0, "Should have 0 books initially"
    assert status["total_members"] == 0, "Should have 0 members initially"
    assert status["total_borrowed_books"] == 0, "Should have 0 borrowed books initially"
    assert status["available_books"] == 0, "Should have 0 available books initially"
    
    # Add test data
    operations.add_book("123456", "Book 1", "Author 1", "Fiction", 5)
    operations.add_book("789012", "Book 2", "Author 2", "Non-Fiction", 3)
    operations.add_member("M001", "Member 1", "member1@email.com")
    operations.add_member("M002", "Member 2", "member2@email.com")
    
    # Borrow some books
    operations.borrow_book("123456", "M001")
    operations.borrow_book("789012", "M002")
    operations.borrow_book("789012", "M001")
    
    # Test system status
    status = operations.get_system_status()
    assert status["total_books"] == 2, "Should have 2 books"
    assert status["total_members"] == 2, "Should have 2 members"
    assert status["total_borrowed_books"] == 3, "Should have 3 borrowed books"
    assert status["available_books"] == 5, "Should have 5 available books (8 total - 3 borrowed)"
    
    print("✓ test_system_status passed")


def run_all_tests():
    """Run all unit tests."""
    print("Running Mini Library Management System Tests...")
    print("=" * 50)
    
    try:
        test_add_book()
        test_add_member()
        test_search_books()
        test_update_book()
        test_update_member()
        test_delete_book()
        test_delete_member()
        test_borrow_book()
        test_return_book()
        test_system_status()
        
        print("=" * 50)
        print("✓ All tests passed successfully!")
        
    except AssertionError as e:
        print(f"✗ Test failed: {e}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return False
    
    return True


if __name__ == "__main__":
    run_all_tests()
