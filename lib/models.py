from sqlalchemy import create_engine, Column, Integer, String, DateTime, ForeignKey, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship, sessionmaker
from datetime import datetime

Base = declarative_base()

class Author(Base):
    __tablename__ = 'authors'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    birth_year = Column(Integer)
    nationality = Column(String(50))
    
    # Relationship
    books = relationship("Book", back_populates="author")
    
    def __repr__(self):
        return f"<Author(id={self.id}, name='{self.name}', birth_year={self.birth_year})>"

class Book(Base):
    __tablename__ = 'books'
    
    id = Column(Integer, primary_key=True)
    title = Column(String(200), nullable=False)
    isbn = Column(String(13), unique=True)
    publication_year = Column(Integer)
    genre = Column(String(50))
    available = Column(Boolean, default=True)
    author_id = Column(Integer, ForeignKey('authors.id'))
    
    # Relationships
    author = relationship("Author", back_populates="books")
    loans = relationship("Loan", back_populates="book")
    
    def __repr__(self):
        return f"<Book(id={self.id}, title='{self.title}', available={self.available})>"

class Member(Base):
    __tablename__ = 'members'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True)
    phone = Column(String(15))
    membership_date = Column(DateTime, default=datetime.utcnow)
    
    # Relationship
    loans = relationship("Loan", back_populates="member")
    
    def __repr__(self):
        return f"<Member(id={self.id}, name='{self.name}', email='{self.email}')>"

class Loan(Base):
    __tablename__ = 'loans'
    
    id = Column(Integer, primary_key=True)
    book_id = Column(Integer, ForeignKey('books.id'))
    member_id = Column(Integer, ForeignKey('members.id'))
    loan_date = Column(DateTime, default=datetime.utcnow)
    due_date = Column(DateTime)
    return_date = Column(DateTime)
    returned = Column(Boolean, default=False)
    
    # Relationships
    book = relationship("Book", back_populates="loans")
    member = relationship("Member", back_populates="loans")
    
    def __repr__(self):
        return f"<Loan(id={self.id}, book_id={self.book_id}, member_id={self.member_id}, returned={self.returned})>"

# Database setup
engine = create_engine('sqlite:///library.db')
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)