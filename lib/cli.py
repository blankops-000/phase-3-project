import click
from lib.db_helpers import (
    add_author, add_book, add_member, loan_book, return_book,
    get_all_books, get_all_members, get_active_loans, search_books
)
from datetime import datetime

@click.group()
def cli():
    """Library Management System CLI"""
    pass

@cli.group()
def author():
    """Author management commands"""
    pass

@author.command()
@click.option('--name', prompt='Author name', help='Name of the author')
@click.option('--birth-year', type=int, help='Birth year of the author')
@click.option('--nationality', help='Nationality of the author')
def add(name, birth_year, nationality):
    """Add a new author"""
    try:
        author_id = add_author(name, birth_year, nationality)
        click.echo(f"✅ Author added successfully with ID: {author_id}")
    except Exception as e:
        click.echo(f"❌ Error adding author: {e}")

@cli.group()
def book():
    """Book management commands"""
    pass

@book.command()
@click.option('--title', prompt='Book title', help='Title of the book')
@click.option('--isbn', prompt='ISBN', help='ISBN of the book')
@click.option('--author-id', prompt='Author ID', type=int, help='ID of the author')
@click.option('--publication-year', type=int, help='Publication year')
@click.option('--genre', help='Genre of the book')
def add(title, isbn, author_id, publication_year, genre):
    """Add a new book"""
    try:
        book_id = add_book(title, isbn, author_id, publication_year, genre)
        click.echo(f"✅ Book added successfully with ID: {book_id}")
    except Exception as e:
        click.echo(f"❌ Error adding book: {e}")

@book.command()
def list():
    """List all books"""
    books = get_all_books()
    if not books:
        click.echo("📚 No books found in the library.")
        return
    
    click.echo("\n📚 Library Books:")
    click.echo("-" * 80)
    for book in books:
        status = "✅ Available" if book['available'] else "❌ Checked out"
        click.echo(f"ID: {book['id']} | {book['title']} by {book['author']} | {status}")
        if book['genre']:
            click.echo(f"    Genre: {book['genre']}")
        if book['publication_year']:
            click.echo(f"    Published: {book['publication_year']}")
        click.echo()

@book.command()
@click.option('--query', prompt='Search query', help='Search term for title or author')
def search(query):
    """Search books by title or author"""
    books = search_books(query)
    if not books:
        click.echo(f"🔍 No books found matching '{query}'")
        return
    
    click.echo(f"\n🔍 Search results for '{query}':")
    click.echo("-" * 50)
    for book in books:
        status = "✅ Available" if book['available'] else "❌ Checked out"
        click.echo(f"ID: {book['id']} | {book['title']} by {book['author']} | {status}")

@cli.group()
def member():
    """Member management commands"""
    pass

@member.command()
@click.option('--name', prompt='Member name', help='Name of the member')
@click.option('--email', prompt='Email', help='Email address')
@click.option('--phone', help='Phone number')
def add(name, email, phone):
    """Add a new member"""
    try:
        member_id = add_member(name, email, phone)
        click.echo(f"✅ Member added successfully with ID: {member_id}")
    except Exception as e:
        click.echo(f"❌ Error adding member: {e}")

@member.command()
def list():
    """List all members"""
    members = get_all_members()
    if not members:
        click.echo("👥 No members found.")
        return
    
    click.echo("\n👥 Library Members:")
    click.echo("-" * 60)
    for member in members:
        click.echo(f"ID: {member['id']} | {member['name']} | {member['email']}")
        if member['phone']:
            click.echo(f"    Phone: {member['phone']}")
        click.echo(f"    Member since: {member['membership_date'].strftime('%Y-%m-%d')}")
        click.echo()

@cli.group()
def loan():
    """Loan management commands"""
    pass

@loan.command()
@click.option('--book-id', prompt='Book ID', type=int, help='ID of the book to loan')
@click.option('--member-id', prompt='Member ID', type=int, help='ID of the member')
@click.option('--days', default=14, help='Loan duration in days (default: 14)')
def create(book_id, member_id, days):
    """Create a new book loan"""
    try:
        loan_id = loan_book(book_id, member_id, days)
        click.echo(f"✅ Book loaned successfully. Loan ID: {loan_id}")
    except Exception as e:
        click.echo(f"❌ Error creating loan: {e}")

@loan.command()
@click.option('--loan-id', prompt='Loan ID', type=int, help='ID of the loan to return')
def return_cmd(loan_id):
    """Return a book"""
    try:
        return_book(loan_id)
        click.echo(f"✅ Book returned successfully.")
    except Exception as e:
        click.echo(f"❌ Error returning book: {e}")

@loan.command()
def active():
    """List all active loans"""
    loans = get_active_loans()
    if not loans:
        click.echo("📋 No active loans found.")
        return
    
    click.echo("\n📋 Active Loans:")
    click.echo("-" * 70)
    for loan in loans:
        status = "⚠️ OVERDUE" if loan['overdue'] else "✅ On time"
        click.echo(f"Loan ID: {loan['id']} | {loan['book_title']} | {loan['member_name']}")
        click.echo(f"    Loaned: {loan['loan_date'].strftime('%Y-%m-%d')}")
        click.echo(f"    Due: {loan['due_date'].strftime('%Y-%m-%d')} | {status}")
        click.echo()

@cli.command()
def seed():
    """Seed the database with sample data"""
    try:
        # Add sample authors
        author_data = [
            ("J.K. Rowling", 1965, "British"),
            ("George Orwell", 1903, "British"),
            ("Harper Lee", 1926, "American"),
            ("F. Scott Fitzgerald", 1896, "American")
        ]
        
        author_ids = []
        for name, birth_year, nationality in author_data:
            author_id = add_author(name, birth_year, nationality)
            author_ids.append(author_id)
        
        # Add sample books
        book_data = [
            ("Harry Potter and the Philosopher's Stone", "9780747532699", author_ids[0], 1997, "Fantasy"),
            ("1984", "9780451524935", author_ids[1], 1949, "Dystopian Fiction"),
            ("To Kill a Mockingbird", "9780061120084", author_ids[2], 1960, "Fiction"),
            ("The Great Gatsby", "9780743273565", author_ids[3], 1925, "Classic Literature")
        ]
        
        for title, isbn, author_id, pub_year, genre in book_data:
            add_book(title, isbn, author_id, pub_year, genre)
        
        # Add sample members
        member_data = [
            ("Alice Johnson", "alice@email.com", "555-0101"),
            ("Bob Smith", "bob@email.com", "555-0102"),
            ("Carol Davis", "carol@email.com", "555-0103")
        ]
        
        for name, email, phone in member_data:
            add_member(name, email, phone)
        
        click.echo("✅ Database seeded with sample data!")
        click.echo("📚 Added 4 authors and 4 books")
        click.echo("👥 Added 3 members")
        
    except Exception as e:
        click.echo(f"❌ Error seeding database: {e}")

if __name__ == '__main__':
    cli()