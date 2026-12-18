from fastapi import FastAPI
from pydantic import BaseModel, Field, EmailStr, ConfigDict
import uvicorn

app = FastAPI()

data = {
    'email': 'user@example.com',
    'bio': 'This is a sample bio.',
    'age': 30
}

class UserSchema(BaseModel):
    email: EmailStr
    bio: str = Field(..., max_length=300, description="Bio must not exceed 300 characters")
    age: int = Field(..., ge=0, description="Age must be a positive integer")

    model_config = ConfigDict(extra='forbid')

# User = UserSchema(**data)
# print(repr(User))

users = []

@app.post("/users")
def add_user(user: UserSchema):
    users.append(user)
    return users

if __name__ == "__main__":
    uvicorn.run("pydantic_lesson:app", reload=True)