books = []
members = []
genres = ["Adventure", "Comedy", "Drama"]


def add_book(title, author, year):
    new_book = {
        "title": title,
        "author": author,
        "year": year
    }
    if new_book in books:
        return "book exist"
    if new_book not in books:
        books.append(new_book)
    print(books)
    return "book added successfully"


def add_member(name, email, phone):
    new_member = {
        "name": name,
        "email": email,
        "phone": phone
    }
    if new_member in members:
        return "member exist"
    if new_member not in members:
        members.append(new_member)
    print(members)
    return "member added successfully"


def add_genre(genre_name):
    if genre_name in genres:
        return "genre exist"
    if genre_name not in genres:
        genres.append(genre_name)
    print(genres)
    return "genre added successfully"


def remove_book(title, author):
    book_to_remove = {
        "title": title,
        "author": author
    }
    if book_to_remove in books:
        books.remove(book_to_remove)
        return "book removed successfully"
    if book_to_remove not in books:
        return "book not found"


def remove_member(email):
    for member in members:
        if member["email"] == email:
            members.remove(member)
            return "member removed successfully"
    return "member not found"


def remove_genre(genre_name):
    if genre_name in genres:
        genres.remove(genre_name)
        return "genre removed successfully"
    if genre_name not in genres:
        return "genre not found"


def display_books():
    if len(books) == 0:
        print("No books available")
    else:
        print("Books in library:")
        for i in range(len(books)):
            book = books[i]
            print(f"{i+1}. {book['title']} by {book['author']} ({book['year']})")
    return "books displayed successfully"


def display_members():
    if len(members) == 0:
        print("No members registered")
    else:
        print("Library members:")
        for i in range(len(members)):
            member = members[i]
            print(f"{i+1}. {member['name']} - {member['email']} - {member['phone']}")
    return "members displayed successfully"


def display_genres():
    print("Available genres:")
    for i in range(len(genres)):
        print(f"{i+1}. {genres[i]}")
    return "genres displayed successfully"


def search_books_by_title(title):
    found = False
    for book in books:
        if title in book["title"]:
            print(f"Found: {book['title']} by {book['author']}")
            found = True
    if not found:
        print("No books found with that title")
    return "search completed"


def search_books_by_author(author):
    found = False
    for book in books:
        if author in book["author"]:
            print(f"Found: {book['title']} by {book['author']}")
            found = True
    if not found:
        print("No books found by that author")
    return "search completed"


def search_members_by_name(name):
    found = False
    for member in members:
        if name in member["name"]:
            print(f"Found: {member['name']} - {member['email']}")
            found = True
    if not found:
        print("No members found with that name")
    return "search completed"


def get_library_stats():
    print(f"Total books: {len(books)}")
    print(f"Total members: {len(members)}")
    print(f"Total genres: {len(genres)}")
    return "statistics displayed successfully"


def borrow_book(member_email, book_title):

    member_found = None
    for member in members:
        if member["email"] == member_email:
            member_found = member
            break
    
    if not member_found:
        print("Member not found")
        return False

    book_found = None
    for book in books:
        if book["title"] == book_title:
            book_found = book
            break
    
    if not book_found:
        print("Book not found")
        return False
    

    if "borrowed_books" not in member_found:
        member_found["borrowed_books"] = []
    
    if book_title in member_found["borrowed_books"]:
        print("Book already borrowed by this member")
        return False
    

    member_found["borrowed_books"].append(book_title)
    print(f"Book '{book_title}' borrowed by {member_found['name']}")
    return True


def return_book(member_email, book_title):

    member_found = None
    for member in members:
        if member["email"] == member_email:
            member_found = member
            break
    
    if not member_found:
        print("Member not found")
        return False

    if "borrowed_books" not in member_found:
        print("Member has no borrowed books")
        return False
    
    if book_title not in member_found["borrowed_books"]:
        print("Member has not borrowed this book")
        return False
    

    member_found["borrowed_books"].remove(book_title)
    print(f"Book '{book_title}' returned by {member_found['name']}")
    return True


def display_borrowed_books(member_email):

    member_found = None
    for member in members:
        if member["email"] == member_email:
            member_found = member
            break
    
    if not member_found:
        print("Member not found")
        return False
    
    if "borrowed_books" not in member_found or len(member_found["borrowed_books"]) == 0:
        print(f"{member_found['name']} has no borrowed books")
    else:
        print(f"{member_found['name']}'s borrowed books:")
        for book in member_found["borrowed_books"]:
            print(f"- {book}")
    return True


def test_library():
    print("Testing Library System ")
    

    add_book("Harry Potter", "J.K. Rowling", 1997)
    add_book("The Great Gatsby", "F. Scott Fitzgerald", 1925)
    

    add_member("Henry Bio", "henrybio@email.com", "123-456-7890")
    add_member("Jane Smith", "jane@email.com", "098-765-4321")
    

    print("\nLibrary Contents ")
    display_books()
    display_members()
    display_genres()
    

    print("\n Testing Book Borrowing ")
    borrow_book("henrybio@email.com", "Harry Potter")
    borrow_book("henrybio@email.com", "The Great Gatsby")
    

    print("\nBorrowed Books ")
    display_borrowed_books("henrybio@email.com")
    display_borrowed_books("henrybio@email.com")
    

    print("\n Testing Book Returning")
    return_book("henrybio@email.com", "Harry Potter")
    

    print("\nFinal Statistics ")
    get_library_stats()

if __name__ == "__main__":
    test_library()