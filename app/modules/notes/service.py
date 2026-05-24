from app.modules.notes.model import Note
from app.modules.notes.repository import NoteRepository
from app.common.exceptions import NotFound


class NoteService:
    def __init__(self):
        self.repo = NoteRepository()

    async def create_note(self, db, title, content, user_id):
        note = Note(title=title, content=content, user_id=user_id)
        return await self.repo.create(db, note)

    async def get_notes(self, db, user_id):
        return await self.repo.get_all_by_user(db, user_id)

    async def update_note(self, db, note_id, user_id, data):
        note = await self.repo.get_by_id(db, note_id)

        if not note:
            raise NotFound("Note not found")

        if note.user_id != user_id:
            raise NotFound("Not allowed to access this note")

        if data.title is not None:
            note.title = data.title

        if data.content is not None:
            note.content = data.content

        await db.commit()
        await db.refresh(note)
        return note

    async def delete_note(self, db, note_id, user_id):
        note = await self.repo.get_by_id(db, note_id)

        if not note:
            raise NotFound("Note not found")

        if note.user_id != user_id:
            raise NotFound("Not allowed to delete this note")

        await self.repo.delete(db, note)
