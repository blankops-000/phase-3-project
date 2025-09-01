from lib.models import Session, Author, Book, Member, Loan
from datetime import datetime, timedelta
from sqlalchemy.exc import IntegrityError

def get_session():
    """Get a new database session"""
    return Session()

def add_author(name, birth_year=None, nationality=None):
    """Add a new author to the database"""
    session = get_session()
    try:
        author = Author(name=name, birth_year=birth_year, nationality=nationality)
        session.add(author)
        session.commit()
        author_id = author.id
        session.close()
        return author_id
    except Exception as e:
        session.rollback()
        session.close()
        raise e

def add_book(title, isbn, author_id, publication_year=None, genre=None):
    """Add a new book to the database"""
    session = get_session()
    try:
        book = Book(
            title=title,
            isbn=isbn,
            author_id=author_id,
            publication_year=publication_year,
            genre=genre
        )
        session.add(book)
        session.commit()
        book_id = book.id
        session.close()
        return book_id
    except IntegrityError:
        session.rollback()
        session.close()
        raise ValueError("ISBN already exists")
    except Exception as e:
        session.rollback()
        session.close()
        raise e

def add_member(name, email, phone=None):
    """Add a new member to the database"""
    session = get_session()
    try:
        member = Member(name=name, email=email, phone=phone)
        session.add(member)
        session.commit()
        member_id = member.id
        session.close()
        return member_id
    except IntegrityError:
        session.rollback()
        session.close()
        raise ValueError("Email already exists")
    except Exception as e:
        session.rollback()
        session.close()
        raise e

def loan_book(book_id, member_id, days=14):
    """Create a new book loan"""
    session = get_session()
    try:
        # Check if book is available
        book = session.query(Book).filter_by(id=book_id).first()
        if not book:
            raise ValueError("Book not found")
        if not book.available:
            raise ValueError("Book is not available")
        
        # Check if member exists
        member = session.query(Member).filter_by(id=member_id).first()
        if not member:
            raise ValueError("Member not found")
        
        # Create loan
        due_date = datetime.utcnow() + timedelta(days=days)
        loan = Loan(book_id=book_id, member_id=member_id, due_date=due_date)
        
        # Mark book as unavailable
        book.available = False
        
        session.add(loan)
        session.commit()
        loan_id = loan.id
        session.close()
        return loan_id
    except Exception as e:
        session.rollback()
        session.close()
        raise e

def return_book(loan_id):
    """Return a book"""
    session = get_session()
    try:
        loan = session.query(Loan).filter_by(id=loan_id).first()
        if not loan:
            raise ValueError("Loan not found")
        if loan.returned:
            raise ValueError("Book already returned")
        
        # Mark loan as returned
        loan.returned = True
        loan.return_date = datetime.utcnow()
        
        # Mark book as available
        book = session.query(Book).filter_by(id=loan.book_id).first()
        book.available = True
        
        session.commit()
        session.close()
        return True
    except Exception as e:
        session.rollback()
        session.close()
        raise e

def get_all_books():
    """Get all books with author information"""
    session = get_session()
    books = session.query(Book).join(Author).all()
    book_list = []
    for book in books:
        book_dict = {
            'id': book.id,
            'title': book.title,
            'isbn': book.isbn,
            'author': book.author.name,
            'genre': book.genre,
            'publication_year': book.publication_year,
            'available': book.available
        }
        book_list.append(book_dict)
    session.close()
    return book_list

def get_all_members():
    """Get all members"""
    session = get_session()
    members = session.query(Member).all()
    member_list = []
    for member in members:
        member_dict = {
            'id': member.id,
            'name': member.name,
            'email': member.email,
            'phone': member.phone,
            'membership_date': member.membership_date
        }
        member_list.append(member_dict)
    session.close()
    return member_list

def get_active_loans():
    """Get all active loans"""
    session = get_session()
    loans = session.query(Loan).filter_by(returned=False).join(Book).join(Member).all()
    loan_list = []
    for loan in loans:
        loan_dict = {
            'id': loan.id,
            'book_title': loan.book.title,
            'member_name': loan.member.name,
            'loan_date': loan.loan_date,
            'due_date': loan.due_date,
            'overdue': loan.due_date < datetime.utcnow()
        }
        loan_list.append(loan_dict)
    session.close()
    return loan_list

def search_books(query):
    """Search books by title or author name"""
    session = get_session()
    books = session.query(Book).join(Author).filter(
        (Book.title.contains(query)) | (Author.name.contains(query))
    ).all()
    
    book_list = []
    for book in books:
        book_dict = {
            'id': book.id,
            'title': book.title,
            'author': book.author.name,
            'available': book.available
        }
        book_list.append(book_dict)
    session.close()
    return book_list