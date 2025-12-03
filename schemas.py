from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class WaitlistUsers(BaseModel):
    email: Optional[str]=None
    status: Optional[str]=None
    waitlist_rank: Optional[int]=None
    ip_address: Optional[str]=None
    is_verified: Optional[int]=None
    applied_at: Optional[Any]=None
    launch_notified_at: Optional[Any]=None


class ReadWaitlistUsers(BaseModel):
    email: Optional[str]=None
    status: Optional[str]=None
    waitlist_rank: Optional[int]=None
    ip_address: Optional[str]=None
    is_verified: Optional[int]=None
    applied_at: Optional[Any]=None
    launch_notified_at: Optional[Any]=None
    class Config:
        from_attributes = True


class AdminUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    last_login: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadAdminUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    last_login: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class EmailDispatchLogs(BaseModel):
    user_id: Optional[int]=None
    dispatch_type: Optional[str]=None
    recipient_email: Optional[str]=None
    status: Optional[str]=None
    failure_reason: Optional[str]=None
    sent_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadEmailDispatchLogs(BaseModel):
    user_id: Optional[int]=None
    dispatch_type: Optional[str]=None
    recipient_email: Optional[str]=None
    status: Optional[str]=None
    failure_reason: Optional[str]=None
    sent_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class SystemConfigs(BaseModel):
    config_key: Optional[str]=None
    config_value: Optional[str]=None
    updated_by_admin_id: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadSystemConfigs(BaseModel):
    config_key: Optional[str]=None
    config_value: Optional[str]=None
    updated_by_admin_id: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostWaitlistUsers(BaseModel):
    email: Optional[str]=None
    status: Optional[str]=None
    waitlist_rank: Optional[int]=None
    ip_address: Optional[str]=None
    is_verified: Optional[int]=None
    applied_at: Optional[str]=None
    launch_notified_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutWaitlistUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    status: Optional[str]=None
    waitlist_rank: Optional[int]=None
    ip_address: Optional[str]=None
    is_verified: Optional[int]=None
    applied_at: Optional[str]=None
    launch_notified_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostEmailDispatchLogs(BaseModel):
    user_id: Optional[int]=None
    dispatch_type: Optional[str]=None
    recipient_email: Optional[str]=None
    status: Optional[str]=None
    failure_reason: Optional[str]=None
    sent_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutEmailDispatchLogsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    dispatch_type: Optional[str]=None
    recipient_email: Optional[str]=None
    status: Optional[str]=None
    failure_reason: Optional[str]=None
    sent_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostSystemConfigs(BaseModel):
    config_key: Optional[str]=None
    config_value: Optional[str]=None
    updated_by_admin_id: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutSystemConfigsId(BaseModel):
    id: int = Field(...)
    config_key: Optional[str]=None
    config_value: Optional[str]=None
    updated_by_admin_id: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostAdminUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    last_login: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutAdminUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    last_login: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetWaitlistUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_waitlist_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteWaitlistUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_waitlist_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSystemConfigsIdQueryParams(BaseModel):
    """Query parameter validation for get_system_configs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSystemConfigsIdQueryParams(BaseModel):
    """Query parameter validation for delete_system_configs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAdminUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_admin_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAdminUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_admin_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetEmailDispatchLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_email_dispatch_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEmailDispatchLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_email_dispatch_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
