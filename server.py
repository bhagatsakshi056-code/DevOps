from fastapi import FastAPI
from pydantic import BaseModel
# import uvicorn
# 1. Initialize your web server
app = FastAPI()

# 2. This is your server's memory (database)
# to uses this ofr simple database 
movies_db = [
    "Inception",
    "The Matrix",
    "Interstellar"
]

# 3. Define what data a user must send to add a movie
class NewMovie(BaseModel):
    title: str


# --- SERVER ROUTES ---

# Route 1: The Welcome Page (Home)
@app.get("/")
def home():
    return {"message": "Welcome to my very first web server!"}

# Route 2: Get the list of movies
@app.get("/movies")
def get_movies():
    return {"my_favorite_movies": movies_db}

# Route 3: Add a new movie to the list
@app.post("/movies")
def add_movie(movie: NewMovie):
    movies_db.append(movie.title)
    return {"message": f"Successfully added '{movie.title}'!", "current_list": movies_db}
# uvicorn.run(app, host="127.0.0.1", port=8000)