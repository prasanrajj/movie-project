# database.py — database setup
from sqlalchemy import create_engine

# SQLAlchemy is a Python library that helps our Python code communicate with the database.
# create_engine → creates the connection/engine to the database

from sqlalchemy.orm import declarative_base, sessionmaker

# sessionmaker → creates database sessions (used to read/write data)
# declarative_base → creates a Base class from which your database models will inherit
# declarative_base() creates a common parent (Base) that tells SQLAlchemy:
# Classes that inherit from me are database models/tables.
#  database models (like class) will be created as classes that inherit from Base file


DATABASE_URL = "sqlite:///./reviews.db"
# use a SQLite database called ./reviews.db


engine = create_engine(DATABASE_URL)
# engine as the communicative connection manager/bridge between Python and SQLite talks.


SessionLocal = sessionmaker(bind=engine)
# SessionLocal creates a session, session is basically a temporary working conversation with the database.

Base = declarative_base()
# By inheriting from Base as the common parent for your database models we generate tables.
# "class CustomName(Base): is a model that SQLAlchemy should understand as part of my database."


# DATABASE_URL → where the database is
# engine → connection/bridge
# SessionLocal → creates database sessions
# Base → foundation for your database models
