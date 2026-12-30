from fastapi import FastAPI, Depends, status
from app.database import get_db
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.schemas import NoteCreate, NoteRead
from app.models import Note

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.post("/notes", response_model=NoteRead, status_code=status.HTTP_201_CREATED)
async def create_note(payload: NoteCreate, db: Session = Depends(get_db)) -> Note:
    note = Note(title=payload.title, body=payload.body)
    db.add(note)
    db.commit()
    db.refresh(note) # Pulls DB-generated values (id) back onto the ORM object
    return note

@app.get("/notes", response_model=list[NoteRead])
async def list_notes(db: Session = Depends(get_db)) -> list[Note]:
    stmt = select(Note).order_by(Note.id)
    # return list[Row[tuple[Note]]]
    return list(db.scalars(stmt).all())
