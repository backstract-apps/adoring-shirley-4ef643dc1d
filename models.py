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




class WaitlistUsers(Base):
    __tablename__ = 'waitlist_users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    waitlist_rank = Column(Integer, primary_key=False )
    ip_address = Column(String, primary_key=False )
    is_verified = Column(Integer, primary_key=False )
    applied_at = Column(DateTime, primary_key=False )
    launch_notified_at = Column(DateTime, primary_key=False )


class AdminUsers(Base):
    __tablename__ = 'admin_users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    role = Column(String, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    last_login = Column(DateTime, primary_key=False )
    created_at = Column(DateTime, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class EmailDispatchLogs(Base):
    __tablename__ = 'email_dispatch_logs'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    dispatch_type = Column(String, primary_key=False )
    recipient_email = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    failure_reason = Column(String, primary_key=False )
    sent_at = Column(DateTime, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class SystemConfigs(Base):
    __tablename__ = 'system_configs'
    id = Column(Integer, primary_key=True, autoincrement=True )
    config_key = Column(String, primary_key=False )
    config_value = Column(String, primary_key=False )
    updated_by_admin_id = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


