from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    username = Column(String, primary_key=False )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    first_name = Column(String, primary_key=False )
    last_name = Column(String, primary_key=False )
    avatar_url = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    is_verified = Column(Integer, primary_key=False )
    is_admin = Column(Integer, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )
    last_login_at = Column(String, primary_key=False )


class Todos(Base):
    __tablename__ = 'todos'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    category_id = Column(Integer, primary_key=False )
    title = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    due_date = Column(String, primary_key=False )
    priority = Column(Integer, primary_key=False )
    status = Column(String, primary_key=False )
    is_completed = Column(Integer, primary_key=False )
    completed_at = Column(String, primary_key=False )
    is_public = Column(Integer, primary_key=False )
    version_number = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )
    created_by = Column(Integer, primary_key=False )
    updated_by = Column(Integer, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )
    deleted_at = Column(String, primary_key=False )


class Categories(Base):
    __tablename__ = 'categories'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    slug = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    color_code = Column(String, primary_key=False )
    is_default = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )


class Tags(Base):
    __tablename__ = 'tags'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )


class TodoTags(Base):
    __tablename__ = 'todo_tags'
    id = Column(Integer, primary_key=True, autoincrement=True )
    todo_id = Column(Integer, primary_key=False )
    tag_id = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )


class Settings(Base):
    __tablename__ = 'settings'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    theme = Column(String, primary_key=False )
    default_priority = Column(Integer, primary_key=False )
    email_notifications_enabled = Column(Integer, primary_key=False )
    timezone = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )


class Notifications(Base):
    __tablename__ = 'notifications'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    todo_id = Column(Integer, primary_key=False )
    type = Column(String, primary_key=False )
    message = Column(String, primary_key=False )
    is_read = Column(Integer, primary_key=False )
    sent_at = Column(String, primary_key=False )
    read_at = Column(String, primary_key=False )
    created_at = Column(String, primary_key=False )


class Attachments(Base):
    __tablename__ = 'attachments'
    id = Column(Integer, primary_key=True, autoincrement=True )
    todo_id = Column(Integer, primary_key=False )
    file_name = Column(String, primary_key=False )
    file_type = Column(String, primary_key=False )
    file_size = Column(Integer, primary_key=False )
    storage_path = Column(String, primary_key=False )
    uploaded_by = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )


