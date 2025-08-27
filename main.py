from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

user_db = {
    1: {"name": "shyam", "age": 24},
    2: {"name": "Puneet", "age": 25},  # Fixed: age is int
    3: {"name": "Rohit", "age": 26}
}

class User(BaseModel):  # Fixed: PascalCase
    name: str
    age: int

@app.put("/user/db/v1/{user_id}")  # Generalized endpoint
def update_user(user_id: int, user: User):  # Fixed: User with capital U
    if user_id in user_db:
        user_db[user_id] = user.dict()
        print(user_db)
        return {"message": "User updated successfully"}
    else:
        return {"error": "User not found"}
    
@app.delete("/user/db/v1/{user_id}")  # Generalized endpoint
def del_user(user_id: int):
    if user_id in user_db:
        del user_db[user_id]
        return {"message": "User deleted successfully"}
    else:
        return {"error": "User not found"}