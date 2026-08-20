from sqlalchemy import Column, Integer, String
from database import Base


class Review(Base):
    __tablename__ = (
        "reviews"  # ~ to @Entity (instead of hibernate,  SQLAlchemy makes tables here)
    )

    id = Column(Integer, primary_key=True, index=True)
    movie_id = Column(String)
    text = Column(String)
    rating = Column(Integer)
    sentiment = Column(String)
