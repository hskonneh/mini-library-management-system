# Mini Library Management System

A function-based library management system implemented in Python that provides comprehensive CRUD operations for managing books and members, along with borrowing and returning functionality.

## Requirements

- Python 3.12 or higher

## Features

- **Book Management**: Add, search, update, and delete books
- **Member Management**: Add, update, and delete library members
- **Borrowing System**: Borrow and return books with automatic tracking
- **Data Validation**: Comprehensive input validation and data integrity checks
- **Search Functionality**: Search books by title or author with case-insensitive partial matching
- **System Statistics**: Real-time system status and statistics

## System Architecture

The system uses three main data structures:
- **Dictionary** (`books`): Fast ISBN-based book lookup
- **List** (`members`): Simple member management for small datasets
- **Tuple** (`GENRES`): Immutable genre categories

## Files

- `operations.py`: Core library functions and data structures
- `tests.py`: Comprehensive unit tests using assert statements
- `demo.py`: Demonstration script with realistic scenarios
- `README.md`: This documentation file

## Running the System

### Demo Script
Run the demo to see the system in action with realistic scenarios:

```bash
python demo.py
```

The demo will showcase:
- System initialization
- Adding books and members
- Search operations
- CRUD operations
- Borrowing and returning books
- Data integrity validation
- System statistics

### Unit Tests
Run the comprehensive test suite:

```bash
python tests.py
```

The tests cover:
- All CRUD operations
- Data validation
- Edge cases and error handling
- Borrowing/returning logic
- System status functionality

## Data Structure Details

### Books Dictionary
```python
books = {
    "ISBN": {
        "title": "Book Title",
        "author": "Author Name",
        "genre": "Genre",
        "total_copies": 5,
        "borrowed_copies": 2
    }
}
```

### Members List
```python
members = [
    {
        "member_id": "M001",
        "name": "Member Name",
        "email": "email@example.com",
        "borrowed_books": ["ISBN1", "ISBN2"]
    }
]
```

### Available Genres
- Fiction
- Non-Fiction
- Sci-Fi

## Key Functions

### Book Operations
- `add_book(isbn, title, author, genre, total_copies)`: Add a new book
- `search_books(query, by="title")`: Search books by title or author
- `update_book(isbn, **kwargs)`: Update book information
- `delete_book(isbn)`: Remove a book (if no borrowed copies)

### Member Operations
- `add_member(member_id, name, email)`: Add a new member
- `update_member(member_id, **kwargs)`: Update member information
- `delete_member(member_id)`: Remove a member (if no borrowed books)

### Borrowing Operations
- `borrow_book(isbn, member_id)`: Borrow a book
- `return_book(isbn, member_id)`: Return a borrowed book

### System Operations
- `get_system_status()`: Get current system statistics

## Business Rules

### Data Integrity
- ISBNs must be unique across all books
- Member IDs must be unique across all members
- Genres must be from the predefined list
- Total copies must be positive integers

### Borrowing Rules
- Members can borrow maximum 3 books
- Books must be available (total_copies > borrowed_copies)
- Cannot delete books/members with active borrows
- Automatic tracking of borrowed copies

### Validation
- All string parameters must be non-empty
- Genre validation against predefined list
- Type checking for all parameters
- Business rule enforcement

## Error Handling

The system provides comprehensive error handling:
- Input validation for all parameters
- Business rule enforcement
- Graceful failure with boolean return values
- Detailed error messages in test suite

## Code Quality

- **PEP 8 Compliant**: Follows Python style guidelines
- **Comprehensive Documentation**: All functions have detailed docstrings
- **Type Hints**: Clear parameter and return type documentation
- **Error Handling**: Robust validation and error checking
- **Test Coverage**: Extensive unit tests for all functionality

## Example Usage

```python
import operations

# Add a book
operations.add_book("123456", "Python Basics", "John Doe", "Non-Fiction", 5)

# Add a member
operations.add_member("M001", "Alice Johnson", "alice@email.com")

# Search for books
results = operations.search_books("python", "title")

# Borrow a book
operations.borrow_book("123456", "M001")

# Return a book
operations.return_book("123456", "M001")

# Get system status
status = operations.get_system_status()
```

## Testing

The system includes comprehensive unit tests that verify:
- All CRUD operations work correctly
- Data validation prevents invalid inputs
- Business rules are enforced
- Edge cases are handled properly
- System maintains data integrity

Run tests with: `python tests.py`

## Demo

The demo script provides a complete walkthrough of system capabilities:
- Realistic library scenarios
- Step-by-step operation demonstrations
- System status tracking
- Error condition testing

Run demo with: `python demo.py`
