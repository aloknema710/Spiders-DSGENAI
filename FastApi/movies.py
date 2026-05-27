from fastapi import FastAPI,Body
from pydantic import BaseModel,Field
app = FastAPI()

class Movies_data:
    id: int
    title: str
    director: str
    actor: str
    budget: str
    rating: int
    genre: str
    collection: int
    language: str
    year_of_release: str

    def __init__(self,id,title,director,actor,budget,rating,genre,collection,language,year_of_release):
        self.id = id
        self.title = title
        self.director = director
        self.actor = actor
        self.budget = budget
        self.rating = rating
        self.genre = genre
        self.collection = collection
        self.language = language
        self.year_of_release = year_of_release

class MovieDatarequest(BaseModel):
    id: int
    title: str
    director: str = Field(min_length=3)
    actor: str
    budget: str
    rating: int = Field(gt=0,lt=11)
    genre: str
    collection: int
    language: str
    year_of_release: str


movies = [
    Movies_data(
        1,
        "Inception",
        "Christopher Nolan",
        "Leonardo DiCaprio",
        "$160M",
        8.8,
        "Sci-Fi",
        829895144,
        "English",
        "2010"
    ),

    Movies_data(
        2,
        "Interstellar",
        "Christopher Nolan",
        "Matthew McConaughey",
        "$165M",
        8.7,
        "Sci-Fi",
        701729206,
        "English",
        "2014"
    ),

    Movies_data(
        3,
        "Jailer",
        "Nelson Dilipkumar",
        "Rajinikanth",
        "₹200 Cr",
        7.2,
        "Action",
        650,
        "Tamil",
        "2023"
    ),

    Movies_data(
        4,
        "KGF Chapter 2",
        "Prashanth Neel",
        "Yash",
        "₹100 Cr",
        8.3,
        "Action",
        1200,
        "Kannada",
        "2022"
    ),

    Movies_data(
        5,
        "3 Idiots",
        "Rajkumar Hirani",
        "Aamir Khan",
        "₹55 Cr",
        8.4,
        "Comedy/Drama",
        460,
        "Hindi",
        "2009"
    ),

    Movies_data(
        6,
        "Avatar",
        "James Cameron",
        "Sam Worthington",
        "$237M",
        7.9,
        "Fantasy",
        2923706026,
        "English",
        "2009"
    ),
]

@app.get('/')
def get_movs():
    return movies

@app.post('/add_movie')
def add_movie(new_movie=Body()):
    movies.append(new_movie)
    return 'Movie Added Succesfully'