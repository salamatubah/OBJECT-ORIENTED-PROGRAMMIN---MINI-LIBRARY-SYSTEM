# Library Management System

**Student Name:** Salmatu Bah  
**Student ID:** 905005144  
**Class:** DIT1102F  
**Course:** PROG211 - Object-Oriented Programming 1  
**Assignment:** Mini Library Management System (15%)

---

## Overview

A Python-based library management system using lists, dictionaries, and tuples to manage books, members, and borrowing operations.

---

## Data Structures

### Dictionaries
Books and members with labeled attributes:
```python
book = {"isbn": "978-123", "title": "1984", "author": "George Orwell", 
        "genre": "Fiction", "total_copies": 6, "available_copies": 6}

member = {"id": "LIB001", "name": "Sarah Thompson", "email": "sarah@email.com",
          "contact": "555-8901", "borrowed_books": []}
```

### Lists
Collections: `books[]`, `members[]`, `borrowed_books[]`

### Tuples
Valid genres: `VALID_GENRES = ("Fiction", "Non-Fiction", "Sci-Fi")`

---

## Files

- **operations.py** - Core functions and interactive menu
- **demo_alternative.py** - Automated demonstration
- **tests_alternative.py** - 10 unit tests
- **UML_diagram.png** - Hand-drawn diagram
- **DesignRationale.pdf** - Explanation document
- **README.md** - This file

---

## How to Run

### Interactive System
```bash
python operations.py
```
Choose from menu options (1-11) to add books, members, borrow/return books, etc.

### Demo
```bash
python demo_alternative.py
```
Shows all features automatically with sample data.

### Tests
```bash
python tests_alternative.py
```
Runs 10 tests to verify all functions work correctly.

---

## Features

**Book Operations**: Add, search, update, delete, display books  
**Member Operations**: Add, update, delete, display members  
**Borrow/Return**: Borrow books (max 3 per member), return books  
**Validations**: Unique ISBN/ID, valid genres only, deletion restrictions

---

## Business Rules

1. Each book has unique ISBN
2. Each member has unique ID
3. Only 3 genres allowed: Fiction, Non-Fiction, Sci-Fi
4. Members can borrow max 3 books
5. Can't delete books with borrowed copies
6. Can't delete members with borrowed books

---

## Assessment Criteria

| Criteria | Marks |
|----------|-------|
| Dictionary | 20 |
| Lists | 15 |
| Tuples | 15 |
| UML/Documentation | 25 |
| Core Functions | 25 |
| **Total** | **100** |

---

## Contact

**Student**: Salmatu Bah
**ID: 905005144  
**Class**: DIT1102F  
**Instructor**: Amadus Coker (amadus.coker@limkokwing.edu.sl)  
