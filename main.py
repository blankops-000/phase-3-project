#!/usr/bin/env python3
"""
Library Management System
A CLI application for managing library books, authors, members, and loans.

This application demonstrates:
- SQLAlchemy ORM with related tables
- CLI interface using Click
- Proper package structure
- Use of lists, dicts, and tuples
"""

from lib.cli import cli

if __name__ == '__main__':
    cli()