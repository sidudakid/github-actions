from pydantic import BaseModel
from typing import List
from fastapi import FastAPI, HTTPException


app = FastAPI()
class User(BaseModel):
    id: int
    name: str
    origin: str

users: List[User] = []

class Tea(BaseModel):
    id: int
    name: str
    origin: str

teas: List[Tea] = []

@app.get("/health")
def read_root():
    return {"message": "OK"}


@app.get("/teas")
def get_teas():
    return teas

@app.get("/users")
def get_users():
    return users

@app.post("/users")
def add_users(user: User):
    users.append(user)
    return user



@app.post("/teas")
def add_tea(tea: Tea):
    teas.append(tea)
    return tea
@app.put("/users/{user_id}")
def update_user(user_id: int, updated_user: User):
    for index, user in enumerate(users):
        if user.id == user_id:
            users[index] = updated_user
            return updated_user
    raise HTTPException(status_code=404, detail="user not found")



@app.put("/teas/{tea_id}")
def update_tea(tea_id: int, updated_tea: Tea):
    for index, tea in enumerate(teas):
        if tea.id == tea_id:
            teas[index] = updated_tea
            return updated_tea
    raise HTTPException(status_code=404, detail="tea not found")


@app.delete("/teas/{tea_id}")
def delete_tea(tea_id: int):
    for index, tea in enumerate(teas):
        if tea.id == tea_id:
            return teas.pop(index)
    raise HTTPException(status_code=404, detail="tea not found")
