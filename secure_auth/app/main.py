from fastapi import FastAPI

from app.routers.auth import authentication_router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Secure Auth API",
    description="Authentication API built with FastAPI",
    version="1.0.0",
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # your frontend's origin
    allow_methods=["GET", "PUT"],
    allow_headers=["Authorization", "Content-Type"],
    max_age=600,
)
# if __name__ == "main":

app.include_router(authentication_router, prefix="/auth", tags=["Authentication"])


@app.get("/")
def root():
    return {"message": "Secure Auth API is running"}
