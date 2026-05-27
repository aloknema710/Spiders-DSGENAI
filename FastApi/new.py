from fastapi import Body, FastAPI
app = FastAPI()

std_details = [
    {
        "name": "Aarav Sharma",
        "age": 22,
        "stream": "Computer Science",
        "degree": "B.Tech",
        "yop": 2024,
        "marks": 85,
        "grade": "A",
        "university": "Delhi Technological University"
    },
    {
        "name": "Priya Reddy",
        "age": 21,
        "stream": "Electronics and Communication",
        "degree": "B.E",
        "yop": 2023,
        "marks": 78,
        "grade": "B+",
        "university": "Osmania University"
    },
    {
        "name": "Rahul Verma",
        "age": 23,
        "stream": "Mechanical Engineering",
        "degree": "B.Tech",
        "yop": 2022,
        "marks": 82,
        "grade": "A-",
        "university": "IIT Kanpur"
    },
    {
        "name": "Sneha Iyer",
        "age": 22,
        "stream": "Information Technology",
        "degree": "B.Tech",
        "yop": 2024,
        "marks": 90,
        "grade": "A+",
        "university": "Anna University"
    },
    {
        "name": "Karan Mehta",
        "age": 24,
        "stream": "Business Administration",
        "degree": "BBA",
        "yop": 2021,
        "marks": 75,
        "grade": "B",
        "university": "University of Mumbai"
    }
]

@app.get('/')
def allStudentsData():
    return std_details


@app.get('/std/deg')
def BBAstud(degree):
    eng_stds = []
    for std in std_details:
        if std['degree'] == degree:
            eng_stds.append(std)

    return eng_stds

@app.get('/std/{degree}')
def stream(degree:str,stream:str):
    new_stds = []
    for std in std_details:
        if std['degree'] == degree and std['stream'] == stream:
            new_stds.append(std)

    return new_stds

# add new std records
@app.post('/new/add_std/')
def add_new_std(new_std=Body()):
    std_details.append(new_std)


# update
@app.put('/update_std/')
def modify_std_record(update=Body()):
    for i in range(len(std_details)):
        if std_details[i].get('name').casefold() == update.get('name').casefold():
            std_details[i] = update
            return {"message":"record updated"}


# delete 
@app.delete('/delete_std/')
def delete_std_details(delete=Body()):
    for i in range(len(std_details)):
        if std_details[i].get('name').casefold() == delete.get('name').casefold():
            std_details.pop(i)
            
            return {"message":"record deleted"}