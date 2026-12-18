# WebDev Final Exam - Social Media App
by Josh Ganhinhin

## Run

```
pip install -r requirements.txt
uvicorn test:app --reload
```
Then open `index.html`. (If you have an old `database.db`, delete it first.)

## Files

```
index.html, pages/, src/css, assets/   frontend
database.py   engine
models.py     tables: users, posts
test.py       FastAPI app
```

## Authentication

- Sign up saves the password as a sha256 hash.
- Log in compares the hash. If it matches, the page saves `user` and `id` in localStorage.
- Log out clears localStorage.

## Authorization

- Feed and Profile redirect to Log in if there is no `user` in localStorage.
- You can delete only your own posts: the server checks `post.user_id == user_id`.

## Documentation

Automatic docs by FastAPI: http://127.0.0.1:8000/docs

| Method | URL | Body | Meaning |
|---|---|---|---|
| POST | /usersRegister | name, password | Create account |
| POST | /usersLogin | name, password | Log in, returns id |
| GET | /profile/{id} | - | Get name and bio |
| PUT | /profile | id, bio | Save bio |
| GET | /posts | - | Get all posts |
| POST | /posts | text, user_id | Create post |
| DELETE | /posts/{id}/{user_id} | - | Delete own post |

Every response has `"status"`: `success`, `failed` or `exists`.
