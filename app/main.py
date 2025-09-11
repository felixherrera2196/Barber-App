from fastapi import FastAPI

from .routers import roles_router, users_router


app = FastAPI()

# Register application routers
app.include_router(roles_router)
app.include_router(users_router)


@app.get("/")
def read_root():
    return {"message": "Hello, world!"}
