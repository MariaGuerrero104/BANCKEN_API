from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="Notes API", version="1.0.0")

# Modelo temporal en memoria para probar
notes_db = []
current_id = 1

class Note(BaseModel):
    id: Optional[int] = None
    title: str
    content: str

class NoteUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None

@app.get("/")
def read_root():
    return {"message": "Notes API is working!"}

@app.get("/notes/", response_model=List[Note])
def get_notes():
    return notes_db

@app.get("/notes/{note_id}", response_model=Note)
def get_note(note_id: int):
    for note in notes_db:
        if note.id == note_id:
            return note
    return {"error": "Note not found"}

@app.post("/notes/", response_model=Note)
def create_note(note: Note):
    global current_id
    note.id = current_id
    current_id += 1
    notes_db.append(note)
    return note

@app.put("/notes/{note_id}", response_model=Note)
def update_note(note_id: int, note_update: NoteUpdate):
    for note in notes_db:
        if note.id == note_id:
            if note_update.title is not None:
                note.title = note_update.title
            if note_update.content is not None:
                note.content = note_update.content
            return note
    return {"error": "Note not found"}

@app.delete("/notes/{note_id}")
def delete_note(note_id: int):
    global notes_db
    for i, note in enumerate(notes_db):
        if note.id == note_id:
            deleted_note = notes_db.pop(i)
            return {"message": f"Note '{deleted_note.title}' deleted"}
    return {"error": "Note not found"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)