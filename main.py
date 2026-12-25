from fastapi import FastAPI,HTTPException
from database import STUDENT_RESULTS


app = FastAPI(title="Student Result App")

@app.post("/results/")
def results(roll_no:str) -> dict | None:
    try:
        return STUDENT_RESULTS.get(roll_no)
    except:
        raise HTTPException(status_code= 500,detail="SEVER DOWN")
    