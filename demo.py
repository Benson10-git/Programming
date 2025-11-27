import operations as lib


# Helper to show member status cleanly
def print_member_status(member_id):
    member = lib.get_member_by_id(member_id)
    if member:
        count = len(member['borrowed_books'])
        print(f"-> {member['name']} (ID {member_id}) now has {count} book(s) borrowed.")


def run_demo():
    print("--- Library Management System Demonstration ---")

    # 1. INITIAL STATUS
    print("\n[1] Initial Status Check (Peter, Benson, Alim)")
    print(f"Dune available copies: {lib.books_data['978-0441172719']['available_copies']}")

    # 2. BORROW (R/U)
    print("\n[2] Borrowing Books")

    # Peter (5255) borrows Dune (3 -> 2 available)
    print(lib.borrow_book("5255", "978-0441172719"))
    print_member_status("5255")

    # Benson (5256) borrows Atomic Habits (6 -> 5 available)
    print(lib.borrow_book("5256", "978-0143124718"))
    print_member_status("5256")

    # 3. RETURN (R/U)
    print("\n[3] Returning Books")
    # Peter returns Dune (2 -> 3 available)
    print(lib.return_book("5255", "978-0441172719"))
    print_member_status("5255")

    # 4. SEARCH (R)
    print("\n[4] Searching")
    print("Search by author 'Whitman':")
    results = lib.search_books("Whitman")
    for isbn, book in results.items():
        print(f"  - Found: {book['title']}")

    # 5. DELETE FAIL (D)
    print("\n[5] Deletion Attempts")

    # Try to delete Benson (FAIL: has Atomic Habits borrowed)
    print(lib.delete_member("5256"))

    # 6. DELETE SUCCESS (D)
    # Return the book first
    lib.return_book("5256", "978-0143124718")

    # Now delete Benson (SUCCESS)
    print(lib.delete_member("5256"))
    print(f"Total members after deletion: {len(lib.members_data)}")


if __name__ == '__main__':
    run_demo()