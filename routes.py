from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine
models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get('/todo_tags/')
async def get_todo_tags(db: Session = Depends(get_db)):
    try:
        return await service.get_todo_tags(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/attachments/')
async def get_attachments(db: Session = Depends(get_db)):
    try:
        return await service.get_attachments(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/categories/id/')
async def delete_categories_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_categories_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/')
async def get_users(db: Session = Depends(get_db)):
    try:
        return await service.get_users(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/settings/id/')
async def get_settings_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_settings_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/settings/')
async def post_settings(raw_data: schemas.PostSettings, db: Session = Depends(get_db)):
    try:
        return await service.post_settings(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/notifications/id/')
async def get_notifications_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_notifications_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/notifications/')
async def post_notifications(raw_data: schemas.PostNotifications, db: Session = Depends(get_db)):
    try:
        return await service.post_notifications(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/notifications/id/')
async def put_notifications_id(raw_data: schemas.PutNotificationsId, db: Session = Depends(get_db)):
    try:
        return await service.put_notifications_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/notifications/')
async def get_notifications(db: Session = Depends(get_db)):
    try:
        return await service.get_notifications(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/tags/')
async def get_tags(db: Session = Depends(get_db)):
    try:
        return await service.get_tags(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/todo_tags/id/')
async def get_todo_tags_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_todo_tags_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/attachments/id/')
async def get_attachments_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_attachments_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/tags/id/')
async def get_tags_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_tags_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/attachments/')
async def post_attachments(raw_data: schemas.PostAttachments, db: Session = Depends(get_db)):
    try:
        return await service.post_attachments(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/categories/id/')
async def get_categories_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_categories_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/categories/')
async def post_categories(raw_data: schemas.PostCategories, db: Session = Depends(get_db)):
    try:
        return await service.post_categories(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/settings/id/')
async def put_settings_id(raw_data: schemas.PutSettingsId, db: Session = Depends(get_db)):
    try:
        return await service.put_settings_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/settings/id/')
async def delete_settings_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_settings_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/todos/id/')
async def get_todos_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_todos_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/todo_tags/id/')
async def put_todo_tags_id(raw_data: schemas.PutTodoTagsId, db: Session = Depends(get_db)):
    try:
        return await service.put_todo_tags_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/todo_tags/id/')
async def delete_todo_tags_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_todo_tags_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/todos/')
async def get_todos(db: Session = Depends(get_db)):
    try:
        return await service.get_todos(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/attachments/id/')
async def put_attachments_id(raw_data: schemas.PutAttachmentsId, db: Session = Depends(get_db)):
    try:
        return await service.put_attachments_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/users/id/')
async def put_users_id(raw_data: schemas.PutUsersId, db: Session = Depends(get_db)):
    try:
        return await service.put_users_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/attachments/id/')
async def delete_attachments_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_attachments_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/categories/')
async def get_categories(db: Session = Depends(get_db)):
    try:
        return await service.get_categories(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/todos/id/')
async def put_todos_id(raw_data: schemas.PutTodosId, db: Session = Depends(get_db)):
    try:
        return await service.put_todos_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/id/')
async def get_users_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/users/')
async def post_users(raw_data: schemas.PostUsers, db: Session = Depends(get_db)):
    try:
        return await service.post_users(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/users/id/')
async def delete_users_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/todos/id/')
async def delete_todos_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_todos_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/todos/')
async def post_todos(raw_data: schemas.PostTodos, db: Session = Depends(get_db)):
    try:
        return await service.post_todos(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/notifications/id/')
async def delete_notifications_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_notifications_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/todo_tags/')
async def post_todo_tags(raw_data: schemas.PostTodoTags, db: Session = Depends(get_db)):
    try:
        return await service.post_todo_tags(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/categories/id/')
async def put_categories_id(raw_data: schemas.PutCategoriesId, db: Session = Depends(get_db)):
    try:
        return await service.put_categories_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/settings/')
async def get_settings(db: Session = Depends(get_db)):
    try:
        return await service.get_settings(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/tags/')
async def post_tags(raw_data: schemas.PostTags, db: Session = Depends(get_db)):
    try:
        return await service.post_tags(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/tags/id/')
async def put_tags_id(raw_data: schemas.PutTagsId, db: Session = Depends(get_db)):
    try:
        return await service.put_tags_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/tags/id/')
async def delete_tags_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_tags_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

