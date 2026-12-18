from fastapi import FastAPI
from sqlmodel import Session, select
from contextlib import asynccontextmanager
from database import create_db_and_tables, engine
from fastapi.middleware.cors import CORSMiddleware
import hashlib
from models import users, posts, Bio

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan)

origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ---------- authentication ----------

@app.post("/usersRegister")
async def register(user: users):
    with Session(engine) as session:
        if session.exec(select(users).where(users.name == user.name)).first():
            return {"status": "exists"}
        user.password = hashlib.sha256(user.password.encode()).hexdigest()
        session.add(user)
        session.commit()
        return {"status": "success"}


@app.post("/usersLogin")
async def login(user: users):
    with Session(engine) as session:
        found = session.exec(select(users).where(users.name == user.name)).first()
        Input_hashed = hashlib.sha256(user.password.encode()).hexdigest()
        if found and found.password == Input_hashed:
            return {"status": "success", "id": found.id}
        return {"status": "failed"}


# ---------- profile ----------

@app.get("/profile/{id}")
async def read_profile(id: int):
    with Session(engine) as session:
        user = session.get(users, id)
        return {"name": user.name, "bio": user.bio}


@app.put("/profile")
async def save_bio(data: Bio):
    with Session(engine) as session:
        user = session.get(users, data.id)
        user.bio = data.bio
        session.add(user)
        session.commit()
        return {"status": "success"}


# ---------- posts ----------

@app.get("/posts")
async def read_posts():
    with Session(engine) as session:
        results = session.exec(select(posts, users).join(users))
        data = []
        for p, u in results:
            data.insert(0, {"id": p.id, "text": p.text, "name": u.name, "user_id": u.id})
        return data


@app.post("/posts")
async def add_post(post: posts):
    with Session(engine) as session:
        session.add(post)
        session.commit()
        return {"status": "success"}


# authorization: only the owner can delete the post
@app.delete("/posts/{id}/{user_id}")
async def delete_post(id: int, user_id: int):
    with Session(engine) as session:
        post = session.get(posts, id)
        if post and post.user_id == user_id:
            session.delete(post)
            session.commit()
            return {"status": "success"}
        return {"status": "failed"}
