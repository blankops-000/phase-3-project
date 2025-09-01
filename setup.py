from setuptools import setup, find_packages

setup(
    name="library-management-system",
    version="1.0.0",
    description="A CLI Library Management System using SQLAlchemy ORM",
    packages=find_packages(),
    install_requires=[
        "SQLAlchemy>=1.4.0",
        "alembic>=1.8.0",
        "click>=8.0.0",
    ],
    entry_points={
        'console_scripts': [
            'library=main:cli',
        ],
    },
    python_requires=">=3.8",
)