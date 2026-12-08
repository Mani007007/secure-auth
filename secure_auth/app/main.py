from fastapi import FastAPI

from app.routers.auth import authentication_router

app = FastAPI(
    title="Secure Auth API",
    description="Authentication API built with FastAPI",
    version="1.0.0",
)

if __name__ == "main":

    app.include_router(authentication_router, prefix="/auth", tags=["Authentication"])
    @app.get("/")
    def root():
        return {"message": "Secure Auth API is running"}
