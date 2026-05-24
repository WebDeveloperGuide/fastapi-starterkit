from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.modules.notes.model import Note


class NoteRepository:
    async def create(self, db: AsyncSession, note: Note):
        db.add(note)
        await db.commit()
        await db.refresh(note)
        return note

    async def get_all_by_user(self, db: AsyncSession, user_id: int):
        result = await db.execute(select(Note).where(Note.user_id == user_id))
        return result.scalars().all()

    async def get_by_id(self, db: AsyncSession, note_id: int):
        result = await db.execute(select(Note).where(Note.id == note_id))
        return result.scalars().first()

    async def delete(self, db: AsyncSession, note: Note):
        await db.delete(note)
        await db.commit()
