from sqlalchemy.orm import Session
from models import Note, User, Category
import schemas
from datetime import datetime

# Operaciones CRUD para Notas
class NoteCRUD:
    def get_notes(self, db: Session, user_id: int, skip: int = 0, limit: int = 100):
        return db.query(Note).filter(
            Note.user_id == user_id, 
            Note.is_active == True
        ).offset(skip).limit(limit).all()
    
    def get_note(self, db: Session, note_id: int, user_id: int):
        return db.query(Note).filter(
            Note.id == note_id, 
            Note.user_id == user_id,
            Note.is_active == True
        ).first()
    
    def create_note(self, db: Session, note: schemas.NoteCreate, user_id: int):
        db_note = Note(
            title=note.title,
            content=note.content,
            user_id=user_id
        )
        db.add(db_note)
        db.commit()
        db.refresh(db_note)
        return db_note
    
    def update_note(self, db: Session, note_id: int, note_update: schemas.NoteUpdate, user_id: int):
        db_note = self.get_note(db, note_id, user_id)
        if db_note:
            update_data = note_update.dict(exclude_unset=True)
            for field, value in update_data.items():
                setattr(db_note, field, value)
            db_note.updated_at = datetime.utcnow()
            db.commit()
            db.refresh(db_note)
        return db_note
    
    def delete_note(self, db: Session, note_id: int, user_id: int):
        db_note = self.get_note(db, note_id, user_id)
        if db_note:
            # Soft delete
            db_note.is_active = False
            db.commit()
            return True
        return False

# Operaciones CRUD para Usuarios
class UserCRUD:
    def get_user_by_email(self, db: Session, email: str):
        return db.query(User).filter(User.email == email).first()
    
    def get_user_by_username(self, db: Session, username: str):
        return db.query(User).filter(User.username == username).first()
    
    def create_user(self, db: Session, user: schemas.UserCreate):
        # En una implementación real, hashearías la contraseña
        db_user = User(
            username=user.username,
            email=user.email,
            password_hash=f"hashed_{user.password}"  # Usar bcrypt en producción
        )
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user

# Instancias globales
note_crud = NoteCRUD()
user_crud = UserCRUD()