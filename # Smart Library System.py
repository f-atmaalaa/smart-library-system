import json
from datetime import date

# ==================================================
# 1) DATA
# ==================================================
FILE_NAME = "library_data.txt"

books = []
members = []
borrowed_books = []   # unified: بدل borrows / current_borrowed_books

# ==================================================
# 2) HELPERS
# ==================================================
def get_number_input(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a number!")

# نفس الدالة باسمها التاني اللي جه في جزء الأعضاء
get_int_input = get_number_input

def find_book(book_id):
    for book in books:
        if str(book["id"]) == str(book_id):
            return book
    return None

def find_member(member_id):
    for m in members:
        if str(m["id"]) == str(member_id):
            return m
    return None

# ==================================================
# 3) SAVE / LOAD
# ==================================================
def load_data():
    global books, members, borrowed_books
    try:
        with open(FILE_NAME, "r") as file:
            data = json.load(file)
            books = data.get("books", [])
            members = data.get("members", [])
            borrowed_books = data.get("borrowed_books", [])
        print("Data loaded successfully!")
    except FileNotFoundError:
        books, members, borrowed_books = [], [], []
        print("New library system started.")
    except (json.JSONDecodeError, KeyError):
        books, members, borrowed_books = [], [], []
        print("Data file is invalid. Starting with empty data.")

    # قيم افتراضية لو البيانات القديمة ناقصها مفاتيح
    for book in books:
        book.setdefault("borrowing_count", 0)
        book.setdefault("copies", 0)
    for member in members:
        member.setdefault("total_fines", 0)

def save_data():
    data = {
        "books": books,
        "members": members,
        "borrowed_books": borrowed_books
    }
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)
    print("Data saved successfully!")

# ==================================================
# 4) MANAGE BOOKS
# ==================================================
def add_book():
    book_id = input("Enter Book ID: ")
    if find_book(book_id):
        print("ERROR: الـ ID ده موجود قبل كده، مينفعش يتكرر")
        return

    book = {
        "id": book_id,
        "title": input("Enter Title: "),
        "author": input("Enter Author: "),
        "category": input("Enter Category: "),
        "copies": get_number_input("Enter Copies: "),
        "borrowing_count": 0
    }
    books.append(book)
    print("Book added successfully!")

def edit_book():
    book_id = input("Enter Book ID to edit: ")
    book = find_book(book_id)
    if not book:
        print("ERROR: Book not found")
        return

    print("1. Title | 2. Author | 3. Category | 4. Copies")
    choice = get_number_input("Choose what to edit: ")
    if choice == 1:
        book["title"] = input("New Title: ")
    elif choice == 2:
        book["author"] = input("New Author: ")
    elif choice == 3:
        book["category"] = input("New Category: ")
    elif choice == 4:
        book["copies"] = get_number_input("New Copies: ")
    else:
        print("Invalid choice")
        return
    print("Book updated successfully!")

def delete_book():
    book_id = input("Enter Book ID to delete: ")
    book = find_book(book_id)
    if not book:
        print("ERROR: Book not found")
        return

    books.remove(book)

    # نشيل سجلات استعارة الكتاب ده
    borrowed_books[:] = [
        loan for loan in borrowed_books
        if str(loan["book_id"]) != str(book_id)
    ]
    print("Book deleted successfully!")

def manage_books():
    while True:
        print("\n===== Manage Books =====")
        print("1. Add Book\n2. Edit Book\n3. Delete Book\n4. Show All Books\n5. Back")
        choice = get_number_input("Choose: ")
        if choice == 1:
            add_book()
        elif choice == 2:
            edit_book()
        elif choice == 3:
            delete_book()
        elif choice == 4:
            for book in books:
                print(book)
            if not books:
                print("No books yet")
        elif choice == 5:
            break
        else:
            print("Invalid choice")

# ==================================================
# 5) MANAGE MEMBERS
# ==================================================
def register_member():
    member_id = get_int_input("Enter Member ID: ")
    if find_member(member_id):
        print("Error: Duplicate ID not allowed!")
        return
    name = input("Enter Name: ")
    phone = input("Enter Phone: ")
    members.append({
        "id": member_id,
        "name": name,
        "phone": phone,
        "total_fines": 0
    })
    print("Member registered!")

def list_members():
    if not members:
        print("No members yet.")
        return
    for m in members:
        print(m)
        borrowed = []
        for r in borrowed_books:
            if str(r["member_id"]) == str(m["id"]) and r["returned"] == False:
                borrowed.append(r["book_id"])
        print(f"  Currently borrowed: {borrowed if borrowed else 'None'}")

def manage_members():
    while True:
        print("\n===== Manage Members =====")
        print("1. Register Member\n2. List Members\n3. Back")
        choice = get_number_input("Choose: ")
        if choice == 1:
            register_member()
        elif choice == 2:
            list_members()
        elif choice == 3:
            break
        else:
            print("Invalid choice")

# ==================================================
# 6) BORROW / RETURN
# ==================================================
def borrow_book():
    print("\n===== Borrow a Book =====")
    book_id = input("Enter Book ID: ")
    member_id = input("Enter Member ID: ")

    selected_book = find_book(book_id)
    if not selected_book:
        print("Book not found!")
        return

    if not find_member(member_id):
        print("Member not found!")
        return

    if selected_book["copies"] <= 0:
        print("No copies available!")
        return

    count = 0
    for loan in borrowed_books:
        if str(loan["member_id"]) == str(member_id) and loan["returned"] == False:
            count += 1

    if count >= 3:
        print("You cannot borrow more than 3 books!")
        return

    loan = {
        "book_id": book_id,
        "member_id": member_id,
        "borrow_date": str(date.today()),
        "returned": False
    }
    borrowed_books.append(loan)
    selected_book["copies"] -= 1
    selected_book["borrowing_count"] += 1
    print("Book borrowed successfully!")

def return_book():
    print("\n===== Return a Book =====")
    book_id = input("Enter Book ID: ")
    member_id = input("Enter Member ID: ")

    selected_loan = None
    for loan in borrowed_books:
        if (str(loan["book_id"]) == str(book_id)
                and str(loan["member_id"]) == str(member_id)
                and loan["returned"] == False):
            selected_loan = loan
            break

    if not selected_loan:
        print("Borrowing record not found!")
        return

    borrow_date = date.fromisoformat(selected_loan["borrow_date"])
    days = (date.today() - borrow_date).days

    late_days = days - 14
    if late_days < 0:
        late_days = 0
    fine = late_days * 5

    book = find_book(book_id)
    if book:
        book["copies"] += 1

    member = find_member(member_id)
    if member:
        member["total_fines"] = member.get("total_fines", 0) + fine

    selected_loan["returned"] = True

    print("\nBook returned successfully!")
    print("Borrowing days:", days)
    print("Late days:", late_days)
    print("Fine:", fine, "EGP")

# ==================================================
# 7) SEARCH / REPORTS
# ==================================================
def search_books():
    keyword = input("Search by Title / Author / Category: ").lower()
    found = False
    for book in books:
        if (keyword in book["title"].lower()
                or keyword in book["author"].lower()
                or keyword in book["category"].lower()):
            print(book)
            found = True
    if not found:
        print("No books found")

def show_reports():
    total_fines = 0
    for member in members:
        total_fines += member.get("total_fines", 0)

    sorted_books = sorted(
        books, key=lambda b: b.get("borrowing_count", 0), reverse=True
    )

    report = "========= Smart Library System =========\n\nTop 5 Most Borrowed Books:\n"
    for i, book in enumerate(sorted_books[:5]):
        report += f"{i+1}. {book['title']} : {book.get('borrowing_count', 0)} times\n"

    report += f"\n----------------------------------\nTotal Fines: {total_fines} EGP"

    print(report)
    with open("report.txt", "w") as f:
        f.write(report)
    print("\nReport saved in report.txt")

# ==================================================
# 8) MAIN MENU
# ==================================================
def main_menu():
    while True:
        print("\n===== Smart Library =====")
        print("1. Manage Books")
        print("2. Manage Members")
        print("3. Borrow a Book")
        print("4. Return a Book")
        print("5. Search")
        print("6. Reports")
        print("7. Save & Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                manage_books()
            elif choice == 2:
                manage_members()
            elif choice == 3:
                borrow_book()
            elif choice == 4:
                return_book()
            elif choice == 5:
                search_books()
            elif choice == 6:
                show_reports()
            elif choice == 7:
                save_data()
                print("Goodbye!")
                break
            else:
                print("Invalid choice! Choose from 1 to 7.")

        except ValueError:
            print("Please enter a number!")

# ==================================================
# 9) START PROGRAM
# ==================================================
if __name__ == "__main__":
    load_data()
    main_menu()