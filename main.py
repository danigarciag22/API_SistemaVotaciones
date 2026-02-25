import uvicorn
from fastapi import FastAPI
from database.session import Base, engine
from routes import voter, candidate, vote

# Create tables in the DB
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Sistema de Votaciones API",
    description="API RESTful para un sistema de votaciones con FastAPI y PostgreSQL",
    version="1.0.0"
)

app.include_router(voter.router)
app.include_router(candidate.router)
app.include_router(vote.router)

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
