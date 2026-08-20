from fastapi import FastAPI

# bring FastAPI tool/class from fastapi package
app = FastAPI()
# app is simply the variable holding that FastAPI   application.


from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import SessionLocal
from models import Review
from schemas import ReviewRequest

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def analyze_review(text):
    good_words = [
        "good",
        "great",
        "amazing",
        "excellent",
        "brilliant",
        "love",
        "fantastic",
        "super",
        "hit",
        "blockbuster",
    ]

    bad_words = [
        "bad",
        "terrible",
        "boring",
        "poor",
        "worst",
        "hate",
        "awful",
        "waste",
    ]

    text = text.lower()

    good_count = sum(word in text for word in good_words)
    bad_count = sum(word in text for word in bad_words)

    if good_count > bad_count:
        return "GOOD"
    elif bad_count > good_count:
        return "BAD"
    else:
        return "AVERAGE"


@app.get("/")
def home():  # @app.m("/url-end-point") is called a decorator. It connects the URL / to the home() function.
    return {"message": "Movie Review Backend is running!"}


@app.get("/reviews/{movie_id}")
def get_reviews(movie_id: str):
    db = SessionLocal()

    reviews = db.query(Review).filter(Review.movie_id == movie_id).all()

    db.close()

    return reviews


@app.post("/reviews")
def add_review(review: ReviewRequest):  # using a  Pydantic models || dict accordingly
    db = SessionLocal()  # database session made, to talk to SQLite.

    new_review = Review(  # python class constructor
        movie_id=review.movieId,
        text=review.text,
        rating=review.rating,
        sentiment=analyze_review(review.text),
    )

    db.add(new_review)  # Put object into the database session
    db.commit()
    db.refresh(
        new_review
    )  # object gets latest database-generated values (like an auto-generated id).
    db.close()

    return new_review


@app.put("/reviews/{review_id}")
def update_review(review_id: int, review: ReviewRequest):
    db = SessionLocal()

    existing_review = db.query(Review).filter(Review.id == review_id).first()

    if not existing_review:
        db.close()
        return {"message": "Review not found"}

    existing_review.text = review.text
    existing_review.rating = review.rating
    existing_review.sentiment = analyze_review(review.text)

    db.commit()
    db.refresh(existing_review)
    db.close()

    return existing_review


@app.delete("/reviews/{review_id}")
def delete_review(review_id: int):
    db = SessionLocal()

    review = db.query(Review).filter(Review.id == review_id).first()

    if not review:
        db.close()
        return {"message": "Review not found"}

    db.delete(review)
    db.commit()
    db.close()

    return {"message": "Review deleted successfully"}


# URL variable →
# value from the URL;
# JSON key → key sent by fetch;
# Pydantic field → the expected/validated JSON structure;
# Python object attribute → review.field;
# SQLAlchemy model field → maps Python model to DB;
# DB column → actual stored field in the table.
