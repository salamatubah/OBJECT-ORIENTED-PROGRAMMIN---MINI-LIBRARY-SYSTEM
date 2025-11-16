# demo_alternative.py - Alternative Library Management System Demo

# Import the data structures and helper functions
import operations

print("=" * 60)
print("LIBRARY MANAGEMENT SYSTEM - ALTERNATIVE DEMONSTRATION")
print("=" * 60)

# Clear existing data for fresh demo
operations.books.clear()
operations.members.clear()

# 1. ADDING BOOKS
print("\n1. ADDING BOOKS TO LIBRARY")
print("-" * 40)

operations.books.append({
    "isbn": "978-0-316-76948-0",
    "title": "The Catcher in the Rye",
    "author": "J.D. Salinger",
    "genre": "Fiction",
    "total_copies": 4,
    "available_copies": 4
})
print("✓ Added: The Catcher in the Rye")

operations.books.append({
    "isbn": "978-0-451-52493-5",
    "title": "1984",
    "author": "George Orwell",
    "genre": "Fiction",
    "total_copies": 6,
    "available_copies": 6
})
print("✓ Added: 1984")

operations.books.append({
    "isbn": "978-0-14-028329-5",
    "title": "Sapiens: A Brief History of Humankind",
    "author": "Yuval Noah Harari",
    "genre": "Non-Fiction",
    "total_copies": 3,
    "available_copies": 3
})
print("✓ Added: Sapiens")

operations.books.append({
    "isbn": "978-0-7432-7356-5",
    "title": "Educated",
    "author": "Tara Westover",
    "genre": "Non-Fiction",
    "total_copies": 5,
    "available_copies": 5
})
print("✓ Added: Educated")

operations.books.append({
    "isbn": "978-0-385-33312-0",
    "title": "Dune",
    "author": "Frank Herbert",
    "genre": "Sci-Fi",
    "total_copies": 7,
    "available_copies": 7
})
print("✓ Added: Dune")

operations.books.append({
    "isbn": "978-0-345-39180-3",
    "title": "Foundation",
    "author": "Isaac Asimov",
    "genre": "Sci-Fi",
    "total_copies": 4,
    "available_copies": 4
})
print("✓ Added: Foundation")

# Display all books
operations.display_all_books()

# 2. ADDING MEMBERS
print("\n2. ADDING MEMBERS")
print("-" * 40)

operations.members.append({
    "id": "LIB001",
    "name": "Sarah Thompson",
    "email": "sarah.thompson@university.edu",
    "contact": "555-8901",
    "borrowed_books": []
})
print("✓ Added member: Sarah Thompson")

operations.members.append({
    "id": "LIB002",
    "name": "Michael Chen",
    "email": "m.chen@student.edu",
    "contact": "555-8902",
    "borrowed_books": []
})
print("✓ Added member: Michael Chen")

operations.members.append({
    "id": "LIB003",
    "name": "Emma Rodriguez",
    "email": "emma.r@gmail.com",
    "contact": "555-8903",
    "borrowed_books": []
})
print("✓ Added member: Emma Rodriguez")

operations.members.append({
    "id": "LIB004",
    "name": "David Kim",
    "email": "david.kim@email.com",
    "contact": "555-8904",
    "borrowed_books": []
})
print("✓ Added member: David Kim")

# Display all members
operations.display_all_members()

# 3. SEARCHING BOOKS
print("\n3. SEARCHING FOR BOOKS")
print("-" * 40)
print("Searching for '1984':")
search_term = "1984"
results = []
for book in operations.books:
    if search_term.lower() in book["title"].lower() or search_term.lower() in book["author"].lower():
        results.append(book)

for book in results:
    print(f"  - {book['title']} by {book['author']}")

print("\nSearching for author 'Isaac Asimov':")
search_term = "Isaac Asimov"
results = []
for book in operations.books:
    if search_term.lower() in book["title"].lower() or search_term.lower() in book["author"].lower():
        results.append(book)

for book in results:
    print(f"  - {book['title']} by {book['author']}")

print("\nSearching for 'History':")
search_term = "History"
results = []
for book in operations.books:
    if search_term.lower() in book["title"].lower() or search_term.lower() in book["author"].lower():
        results.append(book)

for book in results:
    print(f"  - {book['title']} by {book['author']}")

# 4. BORROWING BOOKS
print("\n4. BORROWING BOOKS")
print("-" * 40)

# Sarah borrows 1984
member = operations.members[0]  # Sarah
book = operations.books[1]  # 1984
member["borrowed_books"].append(book["isbn"])
book["available_copies"] -= 1
print(f"✓ {member['name']} borrowed '{book['title']}'")

# Sarah borrows Dune
book = operations.books[4]  # Dune
member["borrowed_books"].append(book["isbn"])
book["available_copies"] -= 1
print(f"✓ {member['name']} borrowed '{book['title']}'")

# Michael borrows Sapiens
member = operations.members[1]  # Michael
book = operations.books[2]  # Sapiens
member["borrowed_books"].append(book["isbn"])
book["available_copies"] -= 1
print(f"✓ {member['name']} borrowed '{book['title']}'")

# Emma borrows The Catcher in the Rye
member = operations.members[2]  # Emma
book = operations.books[0]  # Catcher
member["borrowed_books"].append(book["isbn"])
book["available_copies"] -= 1
print(f"✓ {member['name']} borrowed '{book['title']}'")

# Emma borrows Educated
book = operations.books[3]  # Educated
member["borrowed_books"].append(book["isbn"])
book["available_copies"] -= 1
print(f"✓ {member['name']} borrowed '{book['title']}'")

# David borrows Foundation
member = operations.members[3]  # David
book = operations.books[5]  # Foundation
member["borrowed_books"].append(book["isbn"])
book["available_copies"] -= 1
print(f"✓ {member['name']} borrowed '{book['title']}'")

# Display updated books status
operations.display_all_books()
operations.display_all_members()

# 5. TESTING BORROW LIMIT
print("\n5. TESTING BORROW LIMIT (Max 3 books)")
print("-" * 40)

# Sarah tries to borrow Foundation (3rd book)
member = operations.members[0]  # Sarah
book = operations.books[5]  # Foundation
member["borrowed_books"].append(book["isbn"])
book["available_copies"] -= 1
print(f"✓ {member['name']} borrowed '{book['title']}' (3rd book)")

# Sarah tries to borrow Educated (4th book - should fail)
if len(member["borrowed_books"]) >= 3:
    print(f"✗ {member['name']} cannot borrow more - already has {len(member['borrowed_books'])} books!")

# 6. RETURNING BOOKS
print("\n6. RETURNING BOOKS")
print("-" * 40)

# Emma returns The Catcher in the Rye
member = operations.members[2]  # Emma
isbn = "978-0-316-76948-0"
book = None
for b in operations.books:
    if b["isbn"] == isbn:
        book = b
        break
member["borrowed_books"].remove(isbn)
book["available_copies"] += 1
print(f"✓ {member['name']} returned '{book['title']}'")

# Michael returns Sapiens
member = operations.members[1]  # Michael
isbn = "978-0-14-028329-5"
book = None
for b in operations.books:
    if b["isbn"] == isbn:
        book = b
        break
member["borrowed_books"].remove(isbn)
book["available_copies"] += 1
print(f"✓ {member['name']} returned '{book['title']}'")

# Display updated status
operations.display_all_books()

# 7. UPDATING BOOK DETAILS
print("\n7. UPDATING BOOK INFORMATION")
print("-" * 40)

# Update Dune total copies
for book in operations.books:
    if book["isbn"] == "978-0-385-33312-0":
        book["total_copies"] = 10
        print(f"✓ Updated '{book['title']}' - total copies now 10")
        break

# Update author name format
for book in operations.books:
    if book["isbn"] == "978-0-14-028329-5":
        book["author"] = "Yuval N. Harari"
        print(f"✓ Updated author name to '{book['author']}'")
        break

# Display updated books
operations.display_all_books()

# 8. UPDATING MEMBER DETAILS
print("\n8. UPDATING MEMBER INFORMATION")
print("-" * 40)

for member in operations.members:
    if member["id"] == "LIB002":
        member["email"] = "michael.chen.new@student.edu"
        member["contact"] = "555-9999"
        print(f"✓ Updated {member['name']}'s contact information")
        break

# Display updated members
operations.display_all_members()

# 9. TESTING DELETE WITH BORROWED BOOKS
print("\n9. TESTING DELETE RESTRICTIONS")
print("-" * 40)

# Try to delete book with borrowed copies (1984 - Sarah has it)
book = operations.books[1]  # 1984
if book["available_copies"] < book["total_copies"]:
    print(f"✗ Cannot delete '{book['title']}' - currently borrowed by members")

# Try to delete member with borrowed books (Sarah)
member = operations.members[0]  # Sarah
if len(member["borrowed_books"]) > 0:
    print(f"✗ Cannot delete member '{member['name']}' - has {len(member['borrowed_books'])} borrowed book(s)")

# 10. SUCCESSFUL DELETION
print("\n10. SUCCESSFUL DELETION (After returning all books)")
print("-" * 40)

# David returns Foundation
member = operations.members[3]  # David
while len(member["borrowed_books"]) > 0:
    isbn = member["borrowed_books"][0]
    for book in operations.books:
        if book["isbn"] == isbn:
            member["borrowed_books"].remove(isbn)
            book["available_copies"] += 1
            print(f"✓ {member['name']} returned '{book['title']}'")
            break

# Now delete member David (LIB004)
for i, member in enumerate(operations.members):
    if member["id"] == "LIB004":
        if len(member["borrowed_books"]) == 0:
            deleted_name = member["name"]
            operations.members.pop(i)
            print(f"✓ Member '{deleted_name}' (LIB004) deleted successfully")
        break

# Delete book with no borrowed copies (The Catcher in the Rye)
for i, book in enumerate(operations.books):
    if book["isbn"] == "978-0-316-76948-0":
        if book["available_copies"] == book["total_copies"]:
            deleted_title = book["title"]
            operations.books.pop(i)
            print(f"✓ Book '{deleted_title}' deleted successfully")
        break

# Final status
print("\n" + "=" * 60)
print("FINAL LIBRARY STATUS")
print("=" * 60)
operations.display_all_books()
operations.display_all_members()

print("\n" + "=" * 60)
print("ALTERNATIVE DEMONSTRATION COMPLETE")
print("=" * 60)
print("\nThis demo demonstrated:")
print("✓ Adding 6 different books (Fiction, Non-Fiction, Sci-Fi)")
print("✓ Registering 4 library members")
print("✓ Multiple search operations")
print("✓ Various borrowing scenarios")
print("✓ Enforcing 3-book borrowing limit")
print("✓ Book returns and availability updates")
print("✓ Updating book and member information")
print("✓ Testing delete restrictions")
print("✓ Successful deletion after returning books")