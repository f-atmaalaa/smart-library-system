# Smart Library System

A console-based library management system built with Python.

## Features

- Add, edit, delete, and view books
- Register members and view their currently borrowed books
- Borrow a book (maximum 3 books per member)
- Return a book with automatic late fine calculation
    - Borrowing period: 14 days
    - Fine: 5 EGP per late day
- Search books by title, author, or category
- Reports: top 5 most borrowed books and total fines
- Save and load data automatically using JSON

## How to Run

1. Make sure Python 3 is installed.
2. Run the program:

​```bash
python "Smart Library System.py"
​```

3. Choose an option from the main menu:

​```text
1. Manage Books
2. Manage Members
3. Borrow a Book
4. Return a Book
5. Search
6. Reports
7. Save & Exit
​```

## Data Storage

Books, members, and borrowing records are saved in
`library_data.txt` in JSON format, and the report is
exported to `report.txt`.

## Technologies

- Python 3
- JSON file handling
- datetime
