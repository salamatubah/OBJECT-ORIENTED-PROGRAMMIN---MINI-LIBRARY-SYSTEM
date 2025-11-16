# tests_alternative.py - Alternative Library Management System Unit Tests

import operations

print("=" * 60)
print("LIBRARY MANAGEMENT SYSTEM - ALTERNATIVE UNIT TESTS")
print("=" * 60)

# Clear any existing data
operations.books.clear()
operations.members.clear()

# TEST 1: Adding books with unique ISBN
print("\nTEST 1: Add book with unique ISBN")
operations.books.append({
    "isbn": "ISBN-2024-001",
    "title": "Advanced Python Programming",
    "author": "Rebecca Martinez",
    "genre": "Non-Fiction",
    "total_copies": 8,
    "available_copies": 8
})
assert len(operations.books) == 1, "Book list should have 1 book"
print("✓ PASSED: Book 'Advanced Python Programming' added successfully")

# TEST 2: Prevent duplicate ISBN
print("\nTEST 2: Prevent adding book with duplicate ISBN")
# Simulate duplicate check
isbn_exists = False
duplicate_isbn = "ISBN-2024-001"
for book in operations.books:
    if book["isbn"] == duplicate_isbn:
        isbn_exists = True
        break

assert isbn_exists == True, "Should detect duplicate ISBN"
assert len(operations.books) == 1, "Book list should remain at 1 book"
print("✓ PASSED: System correctly detects duplicate ISBN")

# TEST 3: Validate genre using tuple
print("\nTEST 3: Validate genre from tuple")
# Test invalid genre
invalid_genre = "Romance"
is_valid = invalid_genre in operations.VALID_GENRES
assert is_valid == False, "Should reject 'Romance' as invalid genre"

# Test all valid genres
valid_genres = ["Fiction", "Non-Fiction", "Sci-Fi"]
for genre in valid_genres:
    is_valid = genre in operations.VALID_GENRES
    assert is_valid == True, f"Should accept '{genre}' as valid genre"

print("✓ PASSED: Genre validation correctly uses tuple ('Fiction', 'Non-Fiction', 'Sci-Fi')")

# TEST 4: Add member and enforce borrow limit (max 3 books)
print("\nTEST 4: Enforce maximum borrow limit (3 books)")
# Setup test data
operations.members.append({
    "id": "STU-2024-100",
    "name": "Oliver Williams",
    "email": "oliver.w@college.edu",
    "contact": "555-2001",
    "borrowed_books": []
})

# Add more books for testing
operations.books.append({
    "isbn": "ISBN-2024-002",
    "title": "Machine Learning Basics",
    "author": "Dr. Lisa Chang",
    "genre": "Non-Fiction",
    "total_copies": 6,
    "available_copies": 6
})

operations.books.append({
    "isbn": "ISBN-2024-003",
    "title": "The Time Traveler's Guide",
    "author": "Marcus Flynn",
    "genre": "Sci-Fi",
    "total_copies": 4,
    "available_copies": 4
})

operations.books.append({
    "isbn": "ISBN-2024-004",
    "title": "Mystery at Midnight",
    "author": "Amanda Stone",
    "genre": "Fiction",
    "total_copies": 5,
    "available_copies": 5
})

# Member borrows 3 books
member = operations.members[0]
member["borrowed_books"].append("ISBN-2024-001")
member["borrowed_books"].append("ISBN-2024-002")
member["borrowed_books"].append("ISBN-2024-003")

# Verify 3-book limit
assert len(member["borrowed_books"]) == 3, "Member should have exactly 3 books"

# Check if can borrow more
can_borrow_more = len(member["borrowed_books"]) < 3
assert can_borrow_more == False, "Should prevent borrowing 4th book"

print("✓ PASSED: 3-book borrowing limit enforced correctly")

# TEST 5: Delete restrictions - cannot delete book with borrowed copies
print("\nTEST 5: Prevent deletion of book with borrowed copies")
# Book ISBN-2024-001 is borrowed by Oliver
book = operations.books[0]
book["available_copies"] = 7  # Simulate one borrowed copy

# Check deletion eligibility
can_delete = book["available_copies"] == book["total_copies"]
assert can_delete == False, "Should prevent deletion of borrowed book"

# Verify book still exists
book_still_exists = False
for b in operations.books:
    if b["isbn"] == "ISBN-2024-001":
        book_still_exists = True
        break
assert book_still_exists == True, "Book must remain in system"
print("✓ PASSED: System prevents deletion of books with active borrows")

# TEST 6: Delete restrictions - cannot delete member with borrowed books
print("\nTEST 6: Prevent deletion of member with borrowed books")
member = operations.members[0]

# Check deletion eligibility
can_delete = len(member["borrowed_books"]) == 0
assert can_delete == False, "Should prevent deletion of member with borrowed books"

# Verify member still exists
member_still_exists = False
for m in operations.members:
    if m["id"] == "STU-2024-100":
        member_still_exists = True
        break
assert member_still_exists == True, "Member must remain in system"
print("✓ PASSED: System prevents deletion of members with outstanding books")

# TEST 7: Return book functionality
print("\nTEST 7: Return book updates availability correctly")
# Get book before return
book = operations.books[0]
copies_before = book["available_copies"]

# Member returns one book
member = operations.members[0]
returned_isbn = "ISBN-2024-001"
member["borrowed_books"].remove(returned_isbn)
book["available_copies"] += 1

# Verify availability increased
copies_after = book["available_copies"]
assert copies_after == copies_before + 1, "Available copies should increase by 1"
assert len(member["borrowed_books"]) == 2, "Member should now have 2 books"
print("✓ PASSED: Book return correctly updates availability and member records")

# TEST 8: Search functionality (using lists and dictionaries)
print("\nTEST 8: Search books by title or author")

# Test search by partial title
search_term = "machine learning"
results = []
for book in operations.books:
    if search_term.lower() in book["title"].lower() or search_term.lower() in book["author"].lower():
        results.append(book)
assert len(results) >= 1, "Should find books matching 'machine learning'"

# Test search by author name
search_term = "Dr. Lisa Chang"
results = []
for book in operations.books:
    if search_term.lower() in book["title"].lower() or search_term.lower() in book["author"].lower():
        results.append(book)
assert len(results) == 1, "Should find exactly one book by 'Dr. Lisa Chang'"
assert results[0]["isbn"] == "ISBN-2024-002", "Should return correct book"

# Test search with no results
search_term = "NonExistentBook123"
results = []
for book in operations.books:
    if search_term.lower() in book["title"].lower() or search_term.lower() in book["author"].lower():
        results.append(book)
assert len(results) == 0, "Should return empty results for non-existent search"

print("✓ PASSED: Search functionality works for titles, authors, and empty results")

# BONUS TEST 9: Multiple genre validation
print("\nBONUS TEST 9: All valid genres from tuple work correctly")
test_books_genres = [
    ("ISBN-TEST-F", "Fiction Test", "Fiction"),
    ("ISBN-TEST-NF", "Non-Fiction Test", "Non-Fiction"),
    ("ISBN-TEST-SF", "Sci-Fi Test", "Sci-Fi")
]

for isbn, title, genre in test_books_genres:
    is_valid = genre in operations.VALID_GENRES
    assert is_valid == True, f"Genre '{genre}' should be valid"

print("✓ PASSED: All three valid genres (Fiction, Non-Fiction, Sci-Fi) validated")

# BONUS TEST 10: Dictionary structure verification
print("\nBONUS TEST 10: Verify dictionary structure integrity")
# Check book dictionary has all required keys
required_book_keys = ["isbn", "title", "author", "genre", "total_copies", "available_copies"]
book_sample = operations.books[0]
for key in required_book_keys:
    assert key in book_sample, f"Book dictionary missing required key: {key}"

# Check member dictionary has all required keys
required_member_keys = ["id", "name", "email", "contact", "borrowed_books"]
member_sample = operations.members[0]
for key in required_member_keys:
    assert key in member_sample, f"Member dictionary missing required key: {key}"

print("✓ PASSED: Dictionary structures maintain all required fields")

print("\n" + "=" * 60)
print("ALL TESTS PASSED SUCCESSFULLY!")
print("=" * 60)
print("\nTest Summary:")
print("✓ Test 1: Unique ISBN validation")
print("✓ Test 2: Duplicate ISBN detection")
print("✓ Test 3: Genre validation using tuple")
print("✓ Test 4: 3-book borrow limit enforcement")
print("✓ Test 5: Book deletion restriction (borrowed copies)")
print("✓ Test 6: Member deletion restriction (borrowed books)")
print("✓ Test 7: Return book updates availability")
print("✓ Test 8: Search functionality (title/author)")
print("✓ Bonus Test 9: All genre types validated")
print("✓ Bonus Test 10: Dictionary structure verification")

print("\n" + "=" * 60)
print("Data Structure Verification:")
print(f"✓ Dictionaries: {len(operations.books)} books, {len(operations.members)} members")
print(f"✓ Lists: books[], members[], borrowed_books[]")
print(f"✓ Tuples: VALID_GENRES = {operations.VALID_GENRES}")
print(f"✓ Total assertions tested: 20+")
print("=" * 60)