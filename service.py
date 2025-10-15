from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_todo_tags(db: Session):

    query = db.query(models.TodoTags)

    todo_tags_all = query.all()
    todo_tags_all = (
        [new_data.to_dict() for new_data in todo_tags_all]
        if todo_tags_all
        else todo_tags_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"todo_tags_all": todo_tags_all},
    }
    return res


async def get_attachments(db: Session):

    query = db.query(models.Attachments)

    attachments_all = query.all()
    attachments_all = (
        [new_data.to_dict() for new_data in attachments_all]
        if attachments_all
        else attachments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attachments_all": attachments_all},
    }
    return res


async def delete_categories_id(db: Session, id: int):

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        categories_deleted = record_to_delete.to_dict()
    else:
        categories_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_deleted": categories_deleted},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_settings_id(db: Session, id: int):

    query = db.query(models.Settings)
    query = query.filter(and_(models.Settings.id == id))

    settings_one = query.first()

    settings_one = (
        (
            settings_one.to_dict()
            if hasattr(settings_one, "to_dict")
            else vars(settings_one)
        )
        if settings_one
        else settings_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"settings_one": settings_one},
    }
    return res


async def post_settings(db: Session, raw_data: schemas.PostSettings):
    user_id: int = raw_data.user_id
    theme: str = raw_data.theme
    default_priority: int = raw_data.default_priority
    email_notifications_enabled: int = raw_data.email_notifications_enabled
    timezone: str = raw_data.timezone
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "theme": theme,
        "user_id": user_id,
        "timezone": timezone,
        "updated_at": updated_at,
        "default_priority": default_priority,
        "email_notifications_enabled": email_notifications_enabled,
    }
    new_settings = models.Settings(**record_to_be_added)
    db.add(new_settings)
    db.commit()
    db.refresh(new_settings)
    settings_inserted_record = new_settings.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"settings_inserted_record": settings_inserted_record},
    }
    return res


async def get_notifications_id(db: Session, id: int):

    query = db.query(models.Notifications)
    query = query.filter(and_(models.Notifications.id == id))

    notifications_one = query.first()

    notifications_one = (
        (
            notifications_one.to_dict()
            if hasattr(notifications_one, "to_dict")
            else vars(notifications_one)
        )
        if notifications_one
        else notifications_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notifications_one": notifications_one},
    }
    return res


async def post_notifications(db: Session, raw_data: schemas.PostNotifications):
    user_id: int = raw_data.user_id
    todo_id: int = raw_data.todo_id
    type: str = raw_data.type
    message: str = raw_data.message
    is_read: int = raw_data.is_read
    sent_at: str = raw_data.sent_at
    read_at: str = raw_data.read_at
    created_at: str = raw_data.created_at

    record_to_be_added = {
        "type": type,
        "is_read": is_read,
        "message": message,
        "read_at": read_at,
        "sent_at": sent_at,
        "todo_id": todo_id,
        "user_id": user_id,
        "created_at": created_at,
    }
    new_notifications = models.Notifications(**record_to_be_added)
    db.add(new_notifications)
    db.commit()
    db.refresh(new_notifications)
    notifications_inserted_record = new_notifications.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notifications_inserted_record": notifications_inserted_record},
    }
    return res


async def put_notifications_id(db: Session, raw_data: schemas.PutNotificationsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    todo_id: int = raw_data.todo_id
    type: str = raw_data.type
    message: str = raw_data.message
    is_read: int = raw_data.is_read
    sent_at: str = raw_data.sent_at
    read_at: str = raw_data.read_at
    created_at: str = raw_data.created_at

    query = db.query(models.Notifications)
    query = query.filter(and_(models.Notifications.id == id))
    notifications_edited_record = query.first()

    if notifications_edited_record:
        for key, value in {
            "id": id,
            "type": type,
            "is_read": is_read,
            "message": message,
            "read_at": read_at,
            "sent_at": sent_at,
            "todo_id": todo_id,
            "user_id": user_id,
            "created_at": created_at,
        }.items():
            setattr(notifications_edited_record, key, value)

        db.commit()
        db.refresh(notifications_edited_record)

        notifications_edited_record = (
            notifications_edited_record.to_dict()
            if hasattr(notifications_edited_record, "to_dict")
            else vars(notifications_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notifications_edited_record": notifications_edited_record},
    }
    return res


async def get_notifications(db: Session):

    query = db.query(models.Notifications)

    notifications_all = query.all()
    notifications_all = (
        [new_data.to_dict() for new_data in notifications_all]
        if notifications_all
        else notifications_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notifications_all": notifications_all},
    }
    return res


async def get_tags(db: Session):

    query = db.query(models.Tags)

    tags_all = query.all()
    tags_all = [new_data.to_dict() for new_data in tags_all] if tags_all else tags_all

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_all": tags_all},
    }
    return res


async def get_todo_tags_id(db: Session, id: int):

    query = db.query(models.TodoTags)
    query = query.filter(and_(models.TodoTags.id == id))

    todo_tags_one = query.first()

    todo_tags_one = (
        (
            todo_tags_one.to_dict()
            if hasattr(todo_tags_one, "to_dict")
            else vars(todo_tags_one)
        )
        if todo_tags_one
        else todo_tags_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"todo_tags_one": todo_tags_one},
    }
    return res


async def get_attachments_id(db: Session, id: int):

    query = db.query(models.Attachments)
    query = query.filter(and_(models.Attachments.id == id))

    attachments_one = query.first()

    attachments_one = (
        (
            attachments_one.to_dict()
            if hasattr(attachments_one, "to_dict")
            else vars(attachments_one)
        )
        if attachments_one
        else attachments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attachments_one": attachments_one},
    }
    return res


async def get_tags_id(db: Session, id: int):

    query = db.query(models.Tags)
    query = query.filter(and_(models.Tags.id == id))

    tags_one = query.first()

    tags_one = (
        (tags_one.to_dict() if hasattr(tags_one, "to_dict") else vars(tags_one))
        if tags_one
        else tags_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_one": tags_one},
    }
    return res


async def post_attachments(db: Session, raw_data: schemas.PostAttachments):
    todo_id: int = raw_data.todo_id
    file_name: str = raw_data.file_name
    file_type: str = raw_data.file_type
    file_size: int = raw_data.file_size
    storage_path: str = raw_data.storage_path
    uploaded_by: int = raw_data.uploaded_by
    created_at: str = raw_data.created_at
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "todo_id": todo_id,
        "file_name": file_name,
        "file_size": file_size,
        "file_type": file_type,
        "created_at": created_at,
        "is_deleted": is_deleted,
        "uploaded_by": uploaded_by,
        "storage_path": storage_path,
    }
    new_attachments = models.Attachments(**record_to_be_added)
    db.add(new_attachments)
    db.commit()
    db.refresh(new_attachments)
    attachments_inserted_record = new_attachments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attachments_inserted_record": attachments_inserted_record},
    }
    return res


async def get_categories_id(db: Session, id: int):

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.id == id))

    categories_one = query.first()

    categories_one = (
        (
            categories_one.to_dict()
            if hasattr(categories_one, "to_dict")
            else vars(categories_one)
        )
        if categories_one
        else categories_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_one": categories_one},
    }
    return res


async def post_categories(db: Session, raw_data: schemas.PostCategories):
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    slug: str = raw_data.slug
    description: str = raw_data.description
    color_code: str = raw_data.color_code
    is_default: int = raw_data.is_default
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "name": name,
        "slug": slug,
        "user_id": user_id,
        "color_code": color_code,
        "created_at": created_at,
        "is_default": is_default,
        "is_deleted": is_deleted,
        "updated_at": updated_at,
        "description": description,
    }
    new_categories = models.Categories(**record_to_be_added)
    db.add(new_categories)
    db.commit()
    db.refresh(new_categories)
    categories_inserted_record = new_categories.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_inserted_record": categories_inserted_record},
    }
    return res


async def put_settings_id(db: Session, raw_data: schemas.PutSettingsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    theme: str = raw_data.theme
    default_priority: int = raw_data.default_priority
    email_notifications_enabled: int = raw_data.email_notifications_enabled
    timezone: str = raw_data.timezone
    updated_at: str = raw_data.updated_at

    query = db.query(models.Settings)
    query = query.filter(and_(models.Settings.id == id))
    settings_edited_record = query.first()

    if settings_edited_record:
        for key, value in {
            "id": id,
            "theme": theme,
            "user_id": user_id,
            "timezone": timezone,
            "updated_at": updated_at,
            "default_priority": default_priority,
            "email_notifications_enabled": email_notifications_enabled,
        }.items():
            setattr(settings_edited_record, key, value)

        db.commit()
        db.refresh(settings_edited_record)

        settings_edited_record = (
            settings_edited_record.to_dict()
            if hasattr(settings_edited_record, "to_dict")
            else vars(settings_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"settings_edited_record": settings_edited_record},
    }
    return res


async def delete_settings_id(db: Session, id: int):

    query = db.query(models.Settings)
    query = query.filter(and_(models.Settings.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        settings_deleted = record_to_delete.to_dict()
    else:
        settings_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"settings_deleted": settings_deleted},
    }
    return res


async def get_todos_id(db: Session, id: int):

    query = db.query(models.Todos)
    query = query.filter(and_(models.Todos.id == id))

    todos_one = query.first()

    todos_one = (
        (todos_one.to_dict() if hasattr(todos_one, "to_dict") else vars(todos_one))
        if todos_one
        else todos_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"todos_one": todos_one},
    }
    return res


async def put_todo_tags_id(db: Session, raw_data: schemas.PutTodoTagsId):
    id: int = raw_data.id
    todo_id: int = raw_data.todo_id
    tag_id: int = raw_data.tag_id
    created_at: str = raw_data.created_at

    query = db.query(models.TodoTags)
    query = query.filter(and_(models.TodoTags.id == id))
    todo_tags_edited_record = query.first()

    if todo_tags_edited_record:
        for key, value in {
            "id": id,
            "tag_id": tag_id,
            "todo_id": todo_id,
            "created_at": created_at,
        }.items():
            setattr(todo_tags_edited_record, key, value)

        db.commit()
        db.refresh(todo_tags_edited_record)

        todo_tags_edited_record = (
            todo_tags_edited_record.to_dict()
            if hasattr(todo_tags_edited_record, "to_dict")
            else vars(todo_tags_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"todo_tags_edited_record": todo_tags_edited_record},
    }
    return res


async def delete_todo_tags_id(db: Session, id: int):

    query = db.query(models.TodoTags)
    query = query.filter(and_(models.TodoTags.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        todo_tags_deleted = record_to_delete.to_dict()
    else:
        todo_tags_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"todo_tags_deleted": todo_tags_deleted},
    }
    return res


async def get_todos(db: Session):

    query = db.query(models.Todos)

    todos_all = query.all()
    todos_all = (
        [new_data.to_dict() for new_data in todos_all] if todos_all else todos_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"todos_all": todos_all},
    }
    return res


async def put_attachments_id(db: Session, raw_data: schemas.PutAttachmentsId):
    id: int = raw_data.id
    todo_id: int = raw_data.todo_id
    file_name: str = raw_data.file_name
    file_type: str = raw_data.file_type
    file_size: int = raw_data.file_size
    storage_path: str = raw_data.storage_path
    uploaded_by: int = raw_data.uploaded_by
    created_at: str = raw_data.created_at
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.Attachments)
    query = query.filter(and_(models.Attachments.id == id))
    attachments_edited_record = query.first()

    if attachments_edited_record:
        for key, value in {
            "id": id,
            "todo_id": todo_id,
            "file_name": file_name,
            "file_size": file_size,
            "file_type": file_type,
            "created_at": created_at,
            "is_deleted": is_deleted,
            "uploaded_by": uploaded_by,
            "storage_path": storage_path,
        }.items():
            setattr(attachments_edited_record, key, value)

        db.commit()
        db.refresh(attachments_edited_record)

        attachments_edited_record = (
            attachments_edited_record.to_dict()
            if hasattr(attachments_edited_record, "to_dict")
            else vars(attachments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attachments_edited_record": attachments_edited_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    avatar_url: str = raw_data.avatar_url
    status: str = raw_data.status
    is_verified: int = raw_data.is_verified
    is_admin: int = raw_data.is_admin
    is_deleted: int = raw_data.is_deleted
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    last_login_at: str = raw_data.last_login_at

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "status": status,
            "is_admin": is_admin,
            "username": username,
            "last_name": last_name,
            "avatar_url": avatar_url,
            "created_at": created_at,
            "first_name": first_name,
            "is_deleted": is_deleted,
            "updated_at": updated_at,
            "is_verified": is_verified,
            "last_login_at": last_login_at,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_attachments_id(db: Session, id: int):

    query = db.query(models.Attachments)
    query = query.filter(and_(models.Attachments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        attachments_deleted = record_to_delete.to_dict()
    else:
        attachments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attachments_deleted": attachments_deleted},
    }
    return res


async def get_categories(db: Session):

    query = db.query(models.Categories)

    categories_all = query.all()
    categories_all = (
        [new_data.to_dict() for new_data in categories_all]
        if categories_all
        else categories_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_all": categories_all},
    }
    return res


async def put_todos_id(db: Session, raw_data: schemas.PutTodosId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    category_id: int = raw_data.category_id
    title: str = raw_data.title
    description: str = raw_data.description
    due_date: str = raw_data.due_date
    priority: int = raw_data.priority
    status: str = raw_data.status
    is_completed: int = raw_data.is_completed
    completed_at: str = raw_data.completed_at
    is_public: int = raw_data.is_public
    version_number: int = raw_data.version_number
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    created_by: int = raw_data.created_by
    updated_by: int = raw_data.updated_by
    is_deleted: int = raw_data.is_deleted
    deleted_at: str = raw_data.deleted_at

    query = db.query(models.Todos)
    query = query.filter(and_(models.Todos.id == id))
    todos_edited_record = query.first()

    if todos_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "status": status,
            "user_id": user_id,
            "due_date": due_date,
            "priority": priority,
            "is_public": is_public,
            "created_at": created_at,
            "created_by": created_by,
            "deleted_at": deleted_at,
            "is_deleted": is_deleted,
            "updated_at": updated_at,
            "updated_by": updated_by,
            "category_id": category_id,
            "description": description,
            "completed_at": completed_at,
            "is_completed": is_completed,
            "version_number": version_number,
        }.items():
            setattr(todos_edited_record, key, value)

        db.commit()
        db.refresh(todos_edited_record)

        todos_edited_record = (
            todos_edited_record.to_dict()
            if hasattr(todos_edited_record, "to_dict")
            else vars(todos_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"todos_edited_record": todos_edited_record},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    avatar_url: str = raw_data.avatar_url
    status: str = raw_data.status
    is_verified: int = raw_data.is_verified
    is_admin: int = raw_data.is_admin
    is_deleted: int = raw_data.is_deleted
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    last_login_at: str = raw_data.last_login_at

    record_to_be_added = {
        "email": email,
        "status": status,
        "is_admin": is_admin,
        "username": username,
        "last_name": last_name,
        "avatar_url": avatar_url,
        "created_at": created_at,
        "first_name": first_name,
        "is_deleted": is_deleted,
        "updated_at": updated_at,
        "is_verified": is_verified,
        "last_login_at": last_login_at,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def delete_todos_id(db: Session, id: int):

    query = db.query(models.Todos)
    query = query.filter(and_(models.Todos.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        todos_deleted = record_to_delete.to_dict()
    else:
        todos_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"todos_deleted": todos_deleted},
    }
    return res


async def post_todos(db: Session, raw_data: schemas.PostTodos):
    user_id: int = raw_data.user_id
    category_id: int = raw_data.category_id
    title: str = raw_data.title
    description: str = raw_data.description
    due_date: str = raw_data.due_date
    priority: int = raw_data.priority
    status: str = raw_data.status
    is_completed: int = raw_data.is_completed
    completed_at: str = raw_data.completed_at
    is_public: int = raw_data.is_public
    version_number: int = raw_data.version_number
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    created_by: int = raw_data.created_by
    updated_by: int = raw_data.updated_by
    is_deleted: int = raw_data.is_deleted
    deleted_at: str = raw_data.deleted_at

    record_to_be_added = {
        "title": title,
        "status": status,
        "user_id": user_id,
        "due_date": due_date,
        "priority": priority,
        "is_public": is_public,
        "created_at": created_at,
        "created_by": created_by,
        "deleted_at": deleted_at,
        "is_deleted": is_deleted,
        "updated_at": updated_at,
        "updated_by": updated_by,
        "category_id": category_id,
        "description": description,
        "completed_at": completed_at,
        "is_completed": is_completed,
        "version_number": version_number,
    }
    new_todos = models.Todos(**record_to_be_added)
    db.add(new_todos)
    db.commit()
    db.refresh(new_todos)
    todos_inserted_record = new_todos.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"todos_inserted_record": todos_inserted_record},
    }
    return res


async def delete_notifications_id(db: Session, id: int):

    query = db.query(models.Notifications)
    query = query.filter(and_(models.Notifications.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        notifications_deleted = record_to_delete.to_dict()
    else:
        notifications_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notifications_deleted": notifications_deleted},
    }
    return res


async def post_todo_tags(db: Session, raw_data: schemas.PostTodoTags):
    todo_id: int = raw_data.todo_id
    tag_id: int = raw_data.tag_id
    created_at: str = raw_data.created_at

    record_to_be_added = {
        "tag_id": tag_id,
        "todo_id": todo_id,
        "created_at": created_at,
    }
    new_todo_tags = models.TodoTags(**record_to_be_added)
    db.add(new_todo_tags)
    db.commit()
    db.refresh(new_todo_tags)
    todo_tags_inserted_record = new_todo_tags.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"todo_tags_inserted_record": todo_tags_inserted_record},
    }
    return res


async def put_categories_id(db: Session, raw_data: schemas.PutCategoriesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    slug: str = raw_data.slug
    description: str = raw_data.description
    color_code: str = raw_data.color_code
    is_default: int = raw_data.is_default
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.id == id))
    categories_edited_record = query.first()

    if categories_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "slug": slug,
            "user_id": user_id,
            "color_code": color_code,
            "created_at": created_at,
            "is_default": is_default,
            "is_deleted": is_deleted,
            "updated_at": updated_at,
            "description": description,
        }.items():
            setattr(categories_edited_record, key, value)

        db.commit()
        db.refresh(categories_edited_record)

        categories_edited_record = (
            categories_edited_record.to_dict()
            if hasattr(categories_edited_record, "to_dict")
            else vars(categories_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_edited_record": categories_edited_record},
    }
    return res


async def get_settings(db: Session):

    query = db.query(models.Settings)

    settings_all = query.all()
    settings_all = (
        [new_data.to_dict() for new_data in settings_all]
        if settings_all
        else settings_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"settings_all": settings_all},
    }
    return res


async def post_tags(db: Session, raw_data: schemas.PostTags):
    name: str = raw_data.name
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "name": name,
        "created_at": created_at,
        "updated_at": updated_at,
    }
    new_tags = models.Tags(**record_to_be_added)
    db.add(new_tags)
    db.commit()
    db.refresh(new_tags)
    tags_inserted_record = new_tags.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_inserted_record": tags_inserted_record},
    }
    return res


async def put_tags_id(db: Session, raw_data: schemas.PutTagsId):
    id: int = raw_data.id
    name: str = raw_data.name
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.Tags)
    query = query.filter(and_(models.Tags.id == id))
    tags_edited_record = query.first()

    if tags_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "created_at": created_at,
            "updated_at": updated_at,
        }.items():
            setattr(tags_edited_record, key, value)

        db.commit()
        db.refresh(tags_edited_record)

        tags_edited_record = (
            tags_edited_record.to_dict()
            if hasattr(tags_edited_record, "to_dict")
            else vars(tags_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_edited_record": tags_edited_record},
    }
    return res


async def delete_tags_id(db: Session, id: int):

    query = db.query(models.Tags)
    query = query.filter(and_(models.Tags.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tags_deleted = record_to_delete.to_dict()
    else:
        tags_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_deleted": tags_deleted},
    }
    return res
