from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.modules.notes.schema import NoteCreate, NoteUpdate, NoteOut
from app.modules.notes.service import NoteService
from app.modules.auth.dependencies import get_current_user
from app.common.response import success_response

router = APIRouter(prefix="/notes", tags=["Notes"])

service = NoteService()


@router.post("/", response_model=NoteOut)
async def create_note(
    payload: NoteCreate,
    db: AsyncSession = Depends(get_db),
    user=Depends(get_current_user),
):
    note = await service.create_note(db, payload.title, payload.content, user["id"])

    return success_response(
        data=NoteOut.model_validate(note).model_dump(), message="Note created"
    )


@router.get("/")
async def get_notes(db: AsyncSession = Depends(get_db), user=Depends(get_current_user)):
    notes = await service.get_notes(db, user.id)

    return success_response(
        data=[NoteOut.model_validate(n).model_dump() for n in notes],
        message="Notes fetched",
    )


@router.put("/{note_id}")
async def update_note(
    note_id: int,
    payload: NoteUpdate,
    db: AsyncSession = Depends(get_db),
    user=Depends(get_current_user),
):
    note = await service.update_note(db, note_id, user.id, payload)

    return success_response(
        data=NoteOut.model_validate(note).model_dump(), message="Note updated"
    )


@router.delete("/{note_id}")
async def delete_note(
    note_id: int, db: AsyncSession = Depends(get_db), user=Depends(get_current_user)
):
    await service.delete_note(db, note_id, user.id)

    return success_response(data=None, message="Note deleted")
