from fastapi import FastAPI,HTTPException
from database_scripts.database import get_student,initialize_database

initialize_database()


app = FastAPI(title="Student Result App")

@app.post("/results/")
def results(roll_no:str) -> dict | None:
    
    student = get_student(roll_no)

    if student is None: 
        raise HTTPException(status_code=404, detail= "Student not found")
    
    return student
