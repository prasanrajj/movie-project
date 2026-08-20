from database import Base, engine
from models import Review

# Separate "definition" from "execution".
# models.py defines what the table should look like, database.py defines database configuration
# init_db.py executes the instruction to create it.
# init_db.py became the orchestrator for database initialization and models table creation

Base.metadata.create_all(bind=engine)
# Base.metadata (metadata is the information of classes which inherited Base as parent)
# Telling SQLAlchemy to create the database tables looking at the imported models from Base, connected through this engine


print("Database tables created!")
