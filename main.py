from fastapi import FastAPI
from sqlalchemy import create_engine, text
import os
import uvicorn

app = FastAPI()

# THE DEVOPS BRIDGE: Reading the variable we passed in docker-compose.yml
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///local.db")
print(f"--- Connecting to: {DATABASE_URL} ---") # This will show up in 'docker compose logs'

# Create the DB engine
engine = create_engine(DATABASE_URL)

@app.get("/health")
def health_check():
    return {"status": "healthy", "environment": "local"}

@app.get("/db-health")
def db_health_check():
    try:
        # Try to actually talk to the database
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        return {"status": "database connected successfully"}
    except Exception as e:
        return {"status": "database connection failed", "error": str(e)}

if __name__ == "__main__":
    uvicorn.run(app, "--host", "0.0.0.0", "--port", "8000")
