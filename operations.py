# ==============================================================================
# 1. Data Structures (The Heart of the System)
# ==============================================================================

# TUPLE: Stores valid genres (IMMUTABLE, used for validation)
VALID_GENRES = ('Fiction', 'Non-Fiction', 'Children', 'Poetry', 'Science', 'Self-Help')

# DICTIONARY: Stores all books (KEY is ISBN for O(1) lookup)
books_data = {
    "978-0593448373": {
        "title": "Me Before You Go", "author": "Jojo Moyes",
        "genre": "Fiction", "total_copies": 3, "available_copies": 3
    },
    "978-0134685991": {
        "title": "The dog and the bone", "author": "Aisha Musa",
        "genre": "Children", "total_copies": 5, "available_copies": 5
    },
    "978-0930289232": {
        "title": "Watchmen", "author": "Alan Moore",
        "genre": "Fiction", "total_copies": 4, "available_copies": 4
    },
    "978-0812976023": {
        "title": "Leaves of Grass", "author": "Walt Whitman",
        "genre": "Poetry", "total_copies": 2, "available_copies": 2
    },
    "978-0143124718": {
        "title": "Atomic Habits", "author": "James Clear",
        "genre": "Self-Help", "total_copies": 6, "available_copies": 6
    },
    "978-0441172719": {
        "title": "Dune", "author": "Frank Herbert",
        "genre": "Science", "total_copies": 3, "available_copies": 3
    }
}

# LIST of Dictionaries: Stores all members
members_data = [
    {
        "member_id": "5255", "name": "Peter", "email": "peter@lib.com",
        "borrowed_books": []  # LIST of ISBNs (mutable tracking)
    },
    {
        "member_id": "5256", "name": "Benson", "email": "benson@lib.com",
        "borrowed_books": []
    },
    {
        "member_id": "5257", "name": "Alim", "email": "alim@lib.com",
        "borrowed_books": []
    }
]


# ==============================================================================
# 2. Helper Function
# ==============================================================================

def get_member_by_id(member_id):
    """Finds a member dictionary by ID."""
    for member in members_data:
        if member['member_id'] == member_id:
            return member
    return None


# ==============================================================================
# 3. Core Functions (CRUD + Borrow/Return)
# ==============================================================================

# C - CREATE (Book)
def add_book(isbn, title, author, genre, total_copies):
    if isbn in books_data:
        return "Error: Book already exists."
    if genre not in VALID_GENRES:
        return "Error: Invalid genre."

    total = int(total_copies)
    books_data[isbn] = {
        "title": title, "author": author, "genre": genre,
        "total_copies": total, "available_copies": total
    }
    return f"Success: Book '{title}' added."


# C - CREATE (Member)
def add_member(member_id, name, email):
    if get_member_by_id(member_id):
        return "Error: Member ID already exists."

    members_data.append({
        "member_id": member_id, "name": name, "email": email,
        "borrowed_books": []
    })
    return f"Success: Member '{name}' added."


# R - READ (Search)
def search_books(query):
    """Searches by title or author, case-insensitive."""
    results = {}
    query_lower = query.lower()
    for isbn, book in books_data.items():
        if query_lower in book['title'].lower() or query_lower in book['author'].lower():
            results[isbn] = book
    return results


# U - UPDATE (Book Details)
def update_book(isbn, new_details):
    book = books_data.get(isbn)
    if not book: return "Error: Book not found."

    book.update(new_details)
    return f"Success: Book '{book['title']}' updated."


# D - DELETE (Book)
def delete_book(isbn):
    book = books_data.get(isbn)
    if not book: return "Error: Book not found."

    borrowed = book['total_copies'] - book['available_copies']
    if borrowed > 0:
        return "Error: Cannot delete. Copies are currently borrowed."

    del books_data[isbn]
    return f"Success: Book deleted."


# D - DELETE (Member)
def delete_member(member_id):
    member = get_member_by_id(member_id)
    if not member: return "Error: Member not found."

    if member['borrowed_books']:
        return "Error: Cannot delete. Member has borrowed books."

    global members_data
    # List comprehension (simple filter) to remove the member
    members_data = [m for m in members_data if m['member_id'] != member_id]
    return f"Success: Member deleted."


# BORROW
def borrow_book(member_id, isbn):
    member = get_member_by_id(member_id)
    book = books_data.get(isbn)
    if not member or not book: return "Error: Invalid ID."

    if len(member['borrowed_books']) >= 3:
        return "Error: Member reached maximum 3-book limit."

    if book['available_copies'] <= 0:
        return "Error: No copies available."

    book['available_copies'] -= 1
    member['borrowed_books'].append(isbn)
    return f"Success: '{book['title']}' borrowed by {member['name']}."


# RETURN
def return_book(member_id, isbn):
    member = get_member_by_id(member_id)
    book = books_data.get(isbn)
    if not member or not book: return "Error: Invalid ID."

    if isbn not in member['borrowed_books']:
        return "Error: Member did not borrow this book."

    book['available_copies'] += 1
    member['borrowed_books'].remove(isbn)
    return f"Success: '{book['title']}' returned."