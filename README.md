# Library Management System

A comprehensive CLI application for managing library operations including books, authors, members, and loans. Built with Python, SQLAlchemy ORM, and Click CLI framework.

## Features

- **Author Management**: Add and manage book authors
- **Book Management**: Add, list, and search books
- **Member Management**: Register and manage library members
- **Loan System**: Check out and return books with due date tracking
- **Search Functionality**: Search books by title or author
- **Database Relations**: Properly structured database with foreign key relationships

## Database Schema

The application uses SQLAlchemy ORM with the following related tables:

1. **Authors** - Store author information
2. **Books** - Store book details with author relationships
3. **Members** - Store library member information
4. **Loans** - Track book loans with member and book relationships

## Installation

1. Clone or download the project
2. Install dependencies using Pipenv:
   ```bash
   pipenv install
   ```
3. Activate the virtual environment:
   ```bash
   pipenv shell
   ```

## Usage

Run the application using:
```bash
python main.py [COMMAND] [OPTIONS]
```

### Available Commands

#### Seed Database
```bash
python main.py seed
```
Populates the database with sample data for testing.

#### Author Commands
```bash
# Add a new author
python main.py author add

# Add author with optional details
python main.py author add --name "Jane Austen" --birth-year 1775 --nationality "British"
```

#### Book Commands
```bash
# Add a new book
python main.py book add

# List all books
python main.py book list

# Search books
python main.py book search --query "Harry Potter"
```

#### Member Commands
```bash
# Add a new member
python main.py member add

# List all members
python main.py member list
```

#### Loan Commands
```bash
# Create a loan
python main.py loan create --book-id 1 --member-id 1

# Return a book
python main.py loan return-cmd --loan-id 1

# View active loans
python main.py loan active
```

## Project Structure

```
phase-3-project/
├── lib/
│   ├── __init__.py
│   ├── models.py          # SQLAlchemy models
│   ├── db_helpers.py      # Database helper functions
│   └── cli.py             # CLI interface
├── main.py                # Application entry point
├── Pipfile                # Pipenv dependencies
└── README.md              # This file
```

## Technical Implementation

### Data Structures Used

- **Lists**: Used for storing query results and displaying collections of data
- **Dictionaries**: Used for structured data representation in helper functions
- **Tuples**: Used for seed data and parameter passing

### ORM Relationships

- **One-to-Many**: Author → Books, Member → Loans, Book → Loans
- **Foreign Keys**: Proper referential integrity between tables
- **Back References**: Bidirectional relationships for easy navigation

### Best Practices Implemented

- Proper package structure with `__init__.py`
- Separation of concerns (models, helpers, CLI)
- Error handling and user feedback
- Database session management
- Input validation
- Clear command structure with help text

## Example Workflow

1. **Setup**: Run `python main.py seed` to populate with sample data
2. **Add Member**: `python main.py member add`
3. **Browse Books**: `python main.py book list`
4. **Create Loan**: `python main.py loan create --book-id 1 --member-id 1`
5. **Check Active Loans**: `python main.py loan active`
6. **Return Book**: `python main.py loan return-cmd --loan-id 1`

## Database File

The application creates a SQLite database file `library.db` in the project root directory.