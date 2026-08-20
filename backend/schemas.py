from pydantic import BaseModel, Field

# backend validation


# Pydantic models → receives/validates frontend data
# SQLAlchemy models → represents database table


class ReviewRequest(BaseModel):
    movieId: str
    text: str = Field(min_length=3, max_length=500)
    rating: int = Field(ge=1, le=5)
