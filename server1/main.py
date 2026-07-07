from fastapi import FastAPI, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from contextlib import asynccontextmanager
from database import engine, get_db
from models import *
from schemas import *
import sqlalchemy

@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        print("--> Próba połączenia z bazą w Dockerze...")
        async with engine.connect() as conn:
            # Wykonujemy ultra proste zapytanie testowe
            await conn.execute(sqlalchemy.text("SELECT 1"))
    except:
        print("Nie udalo sie polaczyć z bazą danych")
    finally:    
        print("--> POŁĄCZENIE Z BAZĄ DANYCH DZIĘKI OPCJI A ZAKOŃCZONE SUKCESEM!")
        yield

app = FastAPI(title="Most do Dockera", lifespan=lifespan)

@app.get("/")
async def root():
    return {"status": "Serwer działa, baza w Dockerze też"}

@app.get("/test-db")
async def test_db(db: AsyncSession = Depends(get_db)):
    result = await db.execute(sqlalchemy.text("SELECT current_database();"))
    db_name = result.scalar()
    return {"connected_to_db": db_name}

@app.get("/tasks", response_model=list[TaskResponse])
async def tasks(db: AsyncSession = Depends(get_db)):
    query = sqlalchemy.select(Task)
    result = await db.execute(query)

    tasks = result.scalars().all()
    return tasks;

@app.post("/tasks", response_model = TaskResponse, status_code=status.HTTP_201_CREATED)
async def saveTasks(task_body: TaskCreate, db: AsyncSession = Depends(get_db)):
    
    new_task = Task(
        title = task_body.title,
        description= task_body.description, 
        user_id = task_body.user_id,
        is_completed = False,
        start_time =  task_body.start_time,
        end_time = task_body.end_time,
        date = task_body.date


    )
    db.add(new_task)

    await db.commit()
    await db.refresh(new_task)
    return new_task

@app.delete("/tasks")
async def deleteTask(task_body: TaskDelete, db: AsyncSession = Depends(get_db)):

    query = sqlalchemy.delete()