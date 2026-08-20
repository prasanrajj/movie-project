# Movie Search and Review Application

## Environment Setup
Create a `.env` file inside the `frontend` folder:
VITE_OMDB_API_KEY=your_omdb_api_key

## Features
- Search movies using OMDb API
- Responsive movie gallery
- Movie details
- Add and view reviews
- Star ratings
- Edit and delete reviews
- Review sentiment analysis
- SQLite database

## Tech Stack
- React
- React Router
- FastAPI
- SQLAlchemy
- SQLite

## How to Run

### Frontend
npm install
npm run dev

### Backend
pip install -r requirements.txt
uvicorn main:app --reload


## Project Flow

User
  ↓
Search Page
  ↓
User searches for a movie
  ↓
React sends request to OMDb API
  ↓
OMDb returns movie list
  ↓
React stores movies using useState
  ↓
Movie cards are displayed in a responsive grid
  ↓
User clicks a movie
  ↓
React Router opens MovieDetails page
  ↓
Movie ID is received using useParams
  ↓
Movie details are fetched from OMDb API
  ↓
User writes review + selects rating
  ↓
React sends POST request to FastAPI
  ↓
FastAPI validates the review using Pydantic
  ↓
FastAPI analyzes review sentiment
  ↓
SQLAlchemy saves the review in SQLite
  ↓
React fetches the latest reviews
  ↓
Reviews are displayed as cards
  ↓
User can Edit or Delete a review
  ↓
PUT / DELETE request → FastAPI → SQLite
  ↓
React fetches updated reviews and displays them

## Project Architecture
┌──────────────┐
│    React     │
│  Frontend    │
└──────┬───────┘
       │ HTTP
       ↓
┌──────────────┐
│   FastAPI    │
│   Backend    │
└──────┬───────┘
       │ SQLAlchemy
       ↓
┌──────────────┐
│    SQLite    │
│   Database   │
└──────────────┘

React ───────→ OMDb API
                 ↓
            Movie details

FastAPI ─────→ Sentiment Analysis
                 ↓
            GOOD / BAD / AVERAGE