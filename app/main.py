from fastapi import FastAPI
from app.api.routes import diff, user

app = FastAPI()

# Register routers
app.include_router(diff.router)
app.include_router(user.router)

@app.get("/health")
def health_check():
    return {"status": "ok"}