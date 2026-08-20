# 🎬 Movie Search and Review Application

A full-stack movie search and review application built with React and FastAPI.

## Features

- Search movies by title using the OMDb API
- Responsive movie gallery
- View detailed movie information
- Add movie reviews
- 1–5 star ratings
- Review sentiment analysis: GOOD, BAD, AVERAGE
- Store reviews in SQLite
- View reviews for a movie
- Edit reviews
- Delete reviews
- Input validation
- Loading and error handling
- Responsive UI

## Tech Stack

### Frontend
- React
- React Router
- JavaScript
- CSS
- Vite

### Backend
- Python
- FastAPI
- Pydantic
- SQLAlchemy
- SQLite

### External API
- OMDb API

## Project Structure

```text
movie-project/
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── MovieCard.jsx
│   │   │   └── MovieCard.css
│   │   │
│   │   ├── pages/
│   │   │   ├── SearchPage.jsx
│   │   │   ├── SearchPage.css
│   │   │   ├── MovieDetails.jsx
│   │   │   └── MovieDetails.css
│   │   │
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── main.css
│   │
│   ├── public/
│   ├── index.html
│   ├── package.json
│   ├── package-lock.json
│   └── vite.config.js
│
├── backend/
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   ├── database.py
│   └── init_db.py
│
├── .gitignore
└── README.md