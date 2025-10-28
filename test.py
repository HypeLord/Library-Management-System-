
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))


exec(open('LIBARY ASSIGNMENT.PY').read())

def test_add_book():
    print("Testing add_book...")
    books.clear()
    

    result = add_book("Harry Potter", "J.K. Rowling", 1997)
    if result == "book added successfully":
        print("Adding book works")
    else:
        print("Adding book failed")
    

    result = add_book("Harry Potter", "J.K. Rowling", 1997)
    if result == "book exist":
        print("Duplicate book detection works")
    else:
        print("Duplicate book detection failed")
    

    result = add_book("Harry Potter", "Different Author", 2000)
    if result == "book added successfully":
        print("Same title, different author works")
    else:
        print("Same title, different author failed")

def test_add_member():
    print("\nTesting add_member...")
    members.clear()
    

    result = add_member("Emmanuel K Sheku", "kekuraborbor@gmail.com", "+23272635950")
    if result == "member added successfully":
        print("Adding member works")
    else:
        print("Adding member failed")
    

    result = add_member("Different Name", "kekuraborbor@gmail.com", "999-999-9999")
    if result == "member exist":
        print("Duplicate member detection works")
    else:
        print("Duplicate member detection failed")
    

    result = add_member("Henry Bio", "henrybio@email.com", "123-456-7890")
    if result == "member added successfully":
        print("Different email member works")
    else:
        print("Different email member failed")

def test_add_genre():
    print("\nTesting add_genre...")

    global genres
    genres = ["Adventure", "Comedy", "Drama"]
    

    result = add_genre("Science Fiction")
    if result == "genre added successfully":
        print("Adding new genre works")
    else:
        print("Adding new genre failed")
    

    result = add_genre("Adventure")
    if result == "genre exist":
        print("Duplicate genre detection works")
    else:
        print("Duplicate genre detection failed")

def test_remove_book():
    print("\nTesting remove_book...")
    books.clear()
    

    add_book("Test Book", "Test Author", 2023)
    

    result = remove_book("Test Book", "Test Author")
    if result == "book removed successfully":
        print("Removing book works")
    else:
        print("Removing book failed")
    

    result = remove_book("Non-existent", "Author")
    if result == "book not found":
        print("Non-existent book handling works")
    else:
        print("Non-existent book handling failed")

def test_remove_member():
    print("\nTesting remove_member...")
    members.clear()

    add_member("Test Member", "test@email.com", "123-456-7890")
    

    result = remove_member("test@email.com")
    if result == "member removed successfully":
        print("Removing member works")
    else:
        print("Removing member failed")
    

    result = remove_member("nonexistent@email.com")
    if result == "member not found":
        print("Non-existent member handling works")
    else:
        print("Non-existent member handling failed")

def test_remove_genre():
    print("\nTesting remove_genre...")

    global genres
    genres = ["Adventure", "Comedy", "Drama"]
    

    result = remove_genre("Comedy")
    if result == "genre removed successfully":
        print("Removing genre works")
    else:
        print("Removing genre failed")
    
    # Test removing non-existent genre
    result = remove_genre("Non-existent")
    if result == "genre not found":
        print("Non-existent genre handling works")
    else:
        print("Non-existent genre handling failed")

def test_display_functions():
    print("\nTesting display functions...")
    books.clear()
    members.clear()


    print("Testing empty library display:")
    display_books()
    display_members()
    display_genres()
    

    add_book("Harry Potter", "J.K. Rowling", 1997)
    add_member("John Smith", "john@email.com", "123-456-7890")
    
    print("\nTesting display with data:")
    display_books()
    display_members()
    display_genres()

def test_search_functions():
    print("\nTesting search functions...")
    books.clear()
    members.clear()

    add_book("Harry Potter", "J.K. Rowling", 1997)
    add_book("The Great Gatsby", "F. Scott Fitzgerald", 1925)
    add_book("48 Laws of Power", "Robert Greene", 1998)
    add_member("Henry Bio", "henrybio22@email.com", "123-456-7890")
    add_member("Jane Smith", "jane@email.com", "098-765-4321")
    
    print("Searching for 'Harry':")
    search_books_by_title("Harry")
    
    print("\nSearching for 'Rowling':")
    search_books_by_author("Rowling")
    
    print("\nSearching for 'henry':")
    search_members_by_name("henry")
    
    print("\nSearching for non-existent book:")
    search_books_by_title("Non-existent")
    
    print("\nSearching for non-existent author:")
    search_books_by_author("Non-existent")

def test_library_stats():
    print("\nTesting library statistics...")
    books.clear()
    members.clear()
    
    print("Empty library stats:")
    get_library_stats()
    

    add_book("Test Book", "Test Author", 2023)
    add_member("Test Member", "test@email.com", "123-456-7890")
    
    print("\nLibrary stats with data:")
    get_library_stats()

def test_borrow_return_books():
    print("\nTesting borrow and return books...")
    books.clear()
    members.clear()
    

    add_book("Harry Potter", "J.K. Rowling", 1997)
    add_member("Henry Bio", "henrybio22@email.com", "123-456-7890")
    

    result = borrow_book("henrybio@email.com", "Harry Potter")
    if result == True:
        print("Borrowing book works")
    else:
        print("Borrowing book failed")
    

    result = borrow_book("henrybio@email.com", "Harry Potter")
    if result == False:
        print("Duplicate borrowing detection works")
    else:
        print("Duplicate borrowing detection failed")
    

    result = return_book("henrybio@email.com", "Harry Potter")
    if result == True:
        print("Returning book works")
    else:
        print("Returning book failed")
    

    result = return_book("henrybio@email.com", "Harry Potter")
    if result == False:
        print("Return not borrowed book handling works")
    else:
        print("Return not borrowed book handling failed")

def test_display_borrowed_books():
    print("\nTesting display borrowed books...")
    books.clear()
    members.clear()
    

    add_book("Harry Potter", "J.K. Rowling", 1997)
    add_book("The Great Gatsby", "F. Scott Fitzgerald", 1925)
    add_member("Henry Bio", "henrybio22@email.com", "123-456-7890")
    

    borrow_book("henrybio@email.com", "Harry Potter")
    borrow_book("henrybio@email.com", "The Great Gatsby")
    
    print("Displaying borrowed books:")
    display_borrowed_books("henrybio@email.com")
    

    add_member("Jane Smith", "jane@email.com", "098-765-4321")
    display_borrowed_books("henrybio@email.com")

def test_edge_cases():
    print("\nTesting edge cases...")
    books.clear()
    members.clear()
    

    result = add_book("", "", 0)
    if result == "book added successfully":
        print("Empty string book handling works")
    else:
        print("Empty string book handling failed")
    
    result = add_member("", "", "")
    if result == "member added successfully":
        print("Empty string member handling works")
    else:
        print("Empty string member handling failed")
    

    result = add_book("Book with Special Chars: !@#$%", "Author with Ümlauts", 2023)
    if result == "book added successfully":
        print("Special characters handling works")
    else:
        print("Special characters handling failed")

def run_all_tests():

    print("    LIBRARY MANAGEMENT SYSTEM TESTS")

    test_add_book()
    test_add_member()
    test_add_genre()
    test_remove_book()
    test_remove_member()
    test_remove_genre()
    test_display_functions()
    test_search_functions()
    test_library_stats()
    test_borrow_return_books()
    test_display_borrowed_books()
    test_edge_cases()
    

    print("    ALL TESTS COMPLETED")


if __name__ == "__main__":
    run_all_tests()