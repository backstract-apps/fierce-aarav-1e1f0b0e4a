from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    avatar_url: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    is_admin: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    last_login_at: Optional[Any]=None


class ReadUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    avatar_url: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    is_admin: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    last_login_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Todos(BaseModel):
    user_id: Optional[int]=None
    category_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    due_date: Optional[Any]=None
    priority: Optional[int]=None
    status: Optional[str]=None
    is_completed: Optional[int]=None
    completed_at: Optional[Any]=None
    is_public: Optional[int]=None
    version_number: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    created_by: Optional[int]=None
    updated_by: Optional[int]=None
    is_deleted: Optional[int]=None
    deleted_at: Optional[Any]=None


class ReadTodos(BaseModel):
    user_id: Optional[int]=None
    category_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    due_date: Optional[Any]=None
    priority: Optional[int]=None
    status: Optional[str]=None
    is_completed: Optional[int]=None
    completed_at: Optional[Any]=None
    is_public: Optional[int]=None
    version_number: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    created_by: Optional[int]=None
    updated_by: Optional[int]=None
    is_deleted: Optional[int]=None
    deleted_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Categories(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    slug: Optional[str]=None
    description: Optional[str]=None
    color_code: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadCategories(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    slug: Optional[str]=None
    description: Optional[str]=None
    color_code: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True


class Tags(BaseModel):
    name: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadTags(BaseModel):
    name: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class TodoTags(BaseModel):
    todo_id: Optional[int]=None
    tag_id: Optional[int]=None
    created_at: Optional[Any]=None


class ReadTodoTags(BaseModel):
    todo_id: Optional[int]=None
    tag_id: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Settings(BaseModel):
    user_id: Optional[int]=None
    theme: Optional[str]=None
    default_priority: Optional[int]=None
    email_notifications_enabled: Optional[int]=None
    timezone: Optional[str]=None
    updated_at: Optional[Any]=None


class ReadSettings(BaseModel):
    user_id: Optional[int]=None
    theme: Optional[str]=None
    default_priority: Optional[int]=None
    email_notifications_enabled: Optional[int]=None
    timezone: Optional[str]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Notifications(BaseModel):
    user_id: Optional[int]=None
    todo_id: Optional[int]=None
    type: Optional[str]=None
    message: Optional[str]=None
    is_read: Optional[int]=None
    sent_at: Optional[Any]=None
    read_at: Optional[Any]=None
    created_at: Optional[Any]=None


class ReadNotifications(BaseModel):
    user_id: Optional[int]=None
    todo_id: Optional[int]=None
    type: Optional[str]=None
    message: Optional[str]=None
    is_read: Optional[int]=None
    sent_at: Optional[Any]=None
    read_at: Optional[Any]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Attachments(BaseModel):
    todo_id: Optional[int]=None
    file_name: Optional[str]=None
    file_type: Optional[str]=None
    file_size: Optional[int]=None
    storage_path: Optional[str]=None
    uploaded_by: Optional[int]=None
    created_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadAttachments(BaseModel):
    todo_id: Optional[int]=None
    file_name: Optional[str]=None
    file_type: Optional[str]=None
    file_size: Optional[int]=None
    storage_path: Optional[str]=None
    uploaded_by: Optional[int]=None
    created_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True




class PostSettings(BaseModel):
    user_id: Optional[int]=None
    theme: Optional[str]=None
    default_priority: Optional[int]=None
    email_notifications_enabled: Optional[int]=None
    timezone: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostNotifications(BaseModel):
    user_id: Optional[int]=None
    todo_id: Optional[int]=None
    type: Optional[str]=None
    message: Optional[str]=None
    is_read: Optional[int]=None
    sent_at: Optional[str]=None
    read_at: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutNotificationsId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    todo_id: Optional[int]=None
    type: Optional[str]=None
    message: Optional[str]=None
    is_read: Optional[int]=None
    sent_at: Optional[str]=None
    read_at: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostAttachments(BaseModel):
    todo_id: Optional[int]=None
    file_name: Optional[str]=None
    file_type: Optional[str]=None
    file_size: Optional[int]=None
    storage_path: Optional[str]=None
    uploaded_by: Optional[int]=None
    created_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PostCategories(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    slug: Optional[str]=None
    description: Optional[str]=None
    color_code: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutSettingsId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    theme: Optional[str]=None
    default_priority: Optional[int]=None
    email_notifications_enabled: Optional[int]=None
    timezone: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTodoTagsId(BaseModel):
    id: Optional[int]=None
    todo_id: Optional[int]=None
    tag_id: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutAttachmentsId(BaseModel):
    id: Optional[int]=None
    todo_id: Optional[int]=None
    file_name: Optional[str]=None
    file_type: Optional[str]=None
    file_size: Optional[int]=None
    storage_path: Optional[str]=None
    uploaded_by: Optional[int]=None
    created_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    avatar_url: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    is_admin: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    last_login_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTodosId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    category_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    due_date: Optional[str]=None
    priority: Optional[int]=None
    status: Optional[str]=None
    is_completed: Optional[int]=None
    completed_at: Optional[str]=None
    is_public: Optional[int]=None
    version_number: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    created_by: Optional[int]=None
    updated_by: Optional[int]=None
    is_deleted: Optional[int]=None
    deleted_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    avatar_url: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    is_admin: Optional[int]=None
    is_deleted: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    last_login_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTodos(BaseModel):
    user_id: Optional[int]=None
    category_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    due_date: Optional[str]=None
    priority: Optional[int]=None
    status: Optional[str]=None
    is_completed: Optional[int]=None
    completed_at: Optional[str]=None
    is_public: Optional[int]=None
    version_number: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    created_by: Optional[int]=None
    updated_by: Optional[int]=None
    is_deleted: Optional[int]=None
    deleted_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTodoTags(BaseModel):
    todo_id: Optional[int]=None
    tag_id: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutCategoriesId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    name: Optional[str]=None
    slug: Optional[str]=None
    description: Optional[str]=None
    color_code: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PostTags(BaseModel):
    name: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTagsId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True

