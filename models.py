from sqlmodel import Field, SQLModel

class users(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    password: str
    bio: str = ""

class posts(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    text: str
    user_id: int | None = Field(default=None, foreign_key="users.id")

class Bio(SQLModel):
    id: int
    bio: str
