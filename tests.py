import operations as lib  # Import all functions


# Helper function to ensure tests run on a clean, controlled dataset
def setup_test_data():
    lib.books_data = {
        "TEST01": {"title": "Test Book", "author": "Test Author",
                   "genre": "Fiction", "total_copies": 2, "available_copies": 2}
    }
    lib.members_data = [
        {"member_id": "T5255", "name": "Peter_Test", "email": "p@test.com", "borrowed_books": []}
    ]


# --- The 5 REQUIRED Tests using assert ---
def run_tests():
    print("--- Running Unit Tests ---")

    # Test 1: Add a book successfully
    setup_test_data()
    result = lib.add_book("TEST02", "Success Book", "Tester", "Poetry", 1)
    print(f"Test 1 (Add): {result}")
    assert "Success" in result
    assert "TEST02" in lib.books_data
    print("Test 1 Passed.")

    # Test 2: Add a book with an invalid genre (Negative Test)
    setup_test_data()
    result = lib.add_book("TEST03", "Bad Genre Book", "Author", "Tragedy", 1)
    print(f"Test 2 (Invalid Genre): {result}")
    assert "Error: Invalid genre" in result
    assert "TEST03" not in lib.books_data
    print("Test 2 Passed.")

    # Test 3: Borrow a book successfully and check copies
    setup_test_data()
    result = lib.borrow_book("T5255", "TEST01")
    print(f"Test 3 (Borrow): {result}")
    assert "Success" in result
    # Available copies must decrease from 2 to 1
    assert lib.books_data["TEST01"]["available_copies"] == 1
    print("Test 3 Passed.")

    # Test 4: Borrow when no copies are left (Negative Test)
    setup_test_data()
    lib.borrow_book("T5255", "TEST01")
    lib.books_data["TEST01"]["available_copies"] = 0  # Simulate no copies left

    result = lib.borrow_book("T5255", "TEST01")
    print(f"Test 4 (No Copies): {result}")
    assert "Error: No copies available" in result
    assert lib.books_data["TEST01"]["available_copies"] == 0
    print("Test 4 Passed.")

    # Test 5: Delete a member with borrowed books (Negative Test)
    setup_test_data()
    lib.borrow_book("T5255", "TEST01")  # Give Peter_Test a book
    result = lib.delete_member("T5255")
    print(f"Test 5 (Delete with Books): {result}")
    assert "Error: Cannot delete" in result
    print("Test 5 Passed.")

    print("\n--- All Tests Passed Successfully ---")


if __name__ == '__main__':
    run_tests()