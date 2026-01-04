from fastapi import FastAPI,HTTPException,Request
from db import db_connect

app = FastAPI()

@app.get("/")
def root():
    return {
        "message":"running snowflake"
    }

@app.get("/pinky")
def root():
    return {
        "message":"running snowflake pinky"
    }

@app.get("/students")
def get_students():
    try:
        database = db_connect()
        cursor = database.cursor()
        cursor.execute("select * from student")
        rows = cursor.fetchall()
        result = []
        for x in rows:
            result.append({
                "firstName":x[0],
                "LastName":x[1],
                "email ":x[2],
                "street ":x[3],
                "city":x[4],
                "start_date ":x[5]
   
            })
            print(x,"\n")
        cursor.close()
        database.close()
        return result
    except Exception as err:
        raise HTTPException(status_code=500,detail=str(err))

@app.post("/add-students")
async def add_stud(req:Request):
    try:
        body= await req.json()
        database = db_connect()
        cursor = database.cursor()
        sql = "insert into student values(%s,%s,%s,%s,%s,%s)"
        cursor.execute(sql,(body["first_name"],body["last_name"],body["email"],body["street"],body["city"],body["start_date"]))
        database.commit()
        database.close()
        cursor.close()
        return {
            "message":"student added successfully"
        }


    except Exception as err:
        raise HTTPException(status_code=500,detail=str(err))
    

@app.put("/edit-students/{email}")
async def edit_students(req:Request,email:str):
    try:
        body=await req.json()
        database = db_connect()
        cursor=database.cursor()
        sql = "update student set FIRST_NAME=%s, LAST_NAME=%s,EMAIL=%s,ADDRESS=%s,CITY=%s,START_DATE=%s where EMAIL=%s"
        cursor.execute(sql,(body["first_name"],body["last_name"],body["email"],body["street"],body["city"],body["start_date"],email))
        database.commit()
        database.close()
        cursor.close()
        return {
            "message":"successfully updated"
        }

    except Exception as err:
        raise HTTPException(status_code=500,detail=str(err))
    

@app.delete("/delete-students/{email}")
async def remove_students(email:str):
    try:
        database = db_connect()
        cursor=database.cursor()
        sql = "delete from student where EMAIL=%s"
        cursor.execute(sql,(email))
        database.commit()
        database.close()
        cursor.close()
        return {
            "message":"successfully deleted"
            }

    except Exception as err:
        raise HTTPException(status_code=500,detail=str(err))
    


