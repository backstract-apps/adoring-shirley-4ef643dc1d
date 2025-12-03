from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_waitlist_users_id(db: Session, id: int):

    query = db.query(models.WaitlistUsers)
    query = query.filter(and_(models.WaitlistUsers.id == id))

    waitlist_users_one = query.first()

    waitlist_users_one = (
        (
            waitlist_users_one.to_dict()
            if hasattr(waitlist_users_one, "to_dict")
            else vars(waitlist_users_one)
        )
        if waitlist_users_one
        else waitlist_users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"waitlist_users_one": waitlist_users_one},
    }
    return res


async def post_waitlist_users(db: Session, raw_data: schemas.PostWaitlistUsers):
    email: str = raw_data.email
    status: str = raw_data.status
    waitlist_rank: int = raw_data.waitlist_rank
    ip_address: str = raw_data.ip_address
    is_verified: int = raw_data.is_verified
    applied_at: str = convert_to_datetime(raw_data.applied_at)
    launch_notified_at: str = convert_to_datetime(raw_data.launch_notified_at)

    record_to_be_added = {
        "email": email,
        "status": status,
        "applied_at": applied_at,
        "ip_address": ip_address,
        "is_verified": is_verified,
        "waitlist_rank": waitlist_rank,
        "launch_notified_at": launch_notified_at,
    }
    new_waitlist_users = models.WaitlistUsers(**record_to_be_added)
    db.add(new_waitlist_users)
    db.commit()
    db.refresh(new_waitlist_users)
    waitlist_users_inserted_record = new_waitlist_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"waitlist_users_inserted_record": waitlist_users_inserted_record},
    }
    return res


async def put_waitlist_users_id(db: Session, raw_data: schemas.PutWaitlistUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    status: str = raw_data.status
    waitlist_rank: int = raw_data.waitlist_rank
    ip_address: str = raw_data.ip_address
    is_verified: int = raw_data.is_verified
    applied_at: str = convert_to_datetime(raw_data.applied_at)
    launch_notified_at: str = convert_to_datetime(raw_data.launch_notified_at)

    query = db.query(models.WaitlistUsers)
    query = query.filter(and_(models.WaitlistUsers.id == id))
    waitlist_users_edited_record = query.first()

    if waitlist_users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "status": status,
            "applied_at": applied_at,
            "ip_address": ip_address,
            "is_verified": is_verified,
            "waitlist_rank": waitlist_rank,
            "launch_notified_at": launch_notified_at,
        }.items():
            setattr(waitlist_users_edited_record, key, value)

        db.commit()
        db.refresh(waitlist_users_edited_record)

        waitlist_users_edited_record = (
            waitlist_users_edited_record.to_dict()
            if hasattr(waitlist_users_edited_record, "to_dict")
            else vars(waitlist_users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"waitlist_users_edited_record": waitlist_users_edited_record},
    }
    return res


async def delete_waitlist_users_id(db: Session, id: int):

    query = db.query(models.WaitlistUsers)
    query = query.filter(and_(models.WaitlistUsers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        waitlist_users_deleted = record_to_delete.to_dict()
    else:
        waitlist_users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"waitlist_users_deleted": waitlist_users_deleted},
    }
    return res


async def post_email_dispatch_logs(
    db: Session, raw_data: schemas.PostEmailDispatchLogs
):
    user_id: int = raw_data.user_id
    dispatch_type: str = raw_data.dispatch_type
    recipient_email: str = raw_data.recipient_email
    status: str = raw_data.status
    failure_reason: str = raw_data.failure_reason
    sent_at: str = convert_to_datetime(raw_data.sent_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "status": status,
        "sent_at": sent_at,
        "user_id": user_id,
        "updated_at": updated_at,
        "dispatch_type": dispatch_type,
        "failure_reason": failure_reason,
        "recipient_email": recipient_email,
    }
    new_email_dispatch_logs = models.EmailDispatchLogs(**record_to_be_added)
    db.add(new_email_dispatch_logs)
    db.commit()
    db.refresh(new_email_dispatch_logs)
    email_dispatch_logs_inserted_record = new_email_dispatch_logs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "email_dispatch_logs_inserted_record": email_dispatch_logs_inserted_record
        },
    }
    return res


async def put_email_dispatch_logs_id(
    db: Session, raw_data: schemas.PutEmailDispatchLogsId
):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    dispatch_type: str = raw_data.dispatch_type
    recipient_email: str = raw_data.recipient_email
    status: str = raw_data.status
    failure_reason: str = raw_data.failure_reason
    sent_at: str = convert_to_datetime(raw_data.sent_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.EmailDispatchLogs)
    query = query.filter(and_(models.EmailDispatchLogs.id == id))
    email_dispatch_logs_edited_record = query.first()

    if email_dispatch_logs_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "sent_at": sent_at,
            "user_id": user_id,
            "updated_at": updated_at,
            "dispatch_type": dispatch_type,
            "failure_reason": failure_reason,
            "recipient_email": recipient_email,
        }.items():
            setattr(email_dispatch_logs_edited_record, key, value)

        db.commit()
        db.refresh(email_dispatch_logs_edited_record)

        email_dispatch_logs_edited_record = (
            email_dispatch_logs_edited_record.to_dict()
            if hasattr(email_dispatch_logs_edited_record, "to_dict")
            else vars(email_dispatch_logs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "email_dispatch_logs_edited_record": email_dispatch_logs_edited_record
        },
    }
    return res


async def get_system_configs_id(db: Session, id: int):

    query = db.query(models.SystemConfigs)
    query = query.filter(and_(models.SystemConfigs.id == id))

    system_configs_one = query.first()

    system_configs_one = (
        (
            system_configs_one.to_dict()
            if hasattr(system_configs_one, "to_dict")
            else vars(system_configs_one)
        )
        if system_configs_one
        else system_configs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"system_configs_one": system_configs_one},
    }
    return res


async def post_system_configs(db: Session, raw_data: schemas.PostSystemConfigs):
    config_key: str = raw_data.config_key
    config_value: str = raw_data.config_value
    updated_by_admin_id: int = raw_data.updated_by_admin_id
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "config_key": config_key,
        "created_at": created_at,
        "updated_at": updated_at,
        "config_value": config_value,
        "updated_by_admin_id": updated_by_admin_id,
    }
    new_system_configs = models.SystemConfigs(**record_to_be_added)
    db.add(new_system_configs)
    db.commit()
    db.refresh(new_system_configs)
    system_configs_inserted_record = new_system_configs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"system_configs_inserted_record": system_configs_inserted_record},
    }
    return res


async def put_system_configs_id(db: Session, raw_data: schemas.PutSystemConfigsId):
    id: int = raw_data.id
    config_key: str = raw_data.config_key
    config_value: str = raw_data.config_value
    updated_by_admin_id: int = raw_data.updated_by_admin_id
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.SystemConfigs)
    query = query.filter(and_(models.SystemConfigs.id == id))
    system_configs_edited_record = query.first()

    if system_configs_edited_record:
        for key, value in {
            "id": id,
            "config_key": config_key,
            "created_at": created_at,
            "updated_at": updated_at,
            "config_value": config_value,
            "updated_by_admin_id": updated_by_admin_id,
        }.items():
            setattr(system_configs_edited_record, key, value)

        db.commit()
        db.refresh(system_configs_edited_record)

        system_configs_edited_record = (
            system_configs_edited_record.to_dict()
            if hasattr(system_configs_edited_record, "to_dict")
            else vars(system_configs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"system_configs_edited_record": system_configs_edited_record},
    }
    return res


async def delete_system_configs_id(db: Session, id: int):

    query = db.query(models.SystemConfigs)
    query = query.filter(and_(models.SystemConfigs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        system_configs_deleted = record_to_delete.to_dict()
    else:
        system_configs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"system_configs_deleted": system_configs_deleted},
    }
    return res


async def get_admin_users_id(db: Session, id: int):

    query = db.query(models.AdminUsers)
    query = query.filter(and_(models.AdminUsers.id == id))

    admin_users_one = query.first()

    admin_users_one = (
        (
            admin_users_one.to_dict()
            if hasattr(admin_users_one, "to_dict")
            else vars(admin_users_one)
        )
        if admin_users_one
        else admin_users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"admin_users_one": admin_users_one},
    }
    return res


async def post_admin_users(db: Session, raw_data: schemas.PostAdminUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    is_active: int = raw_data.is_active
    last_login: str = raw_data.last_login
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "role": role,
        "email": email,
        "is_active": is_active,
        "created_at": created_at,
        "last_login": last_login,
        "updated_at": updated_at,
        "password_hash": password_hash,
    }
    new_admin_users = models.AdminUsers(**record_to_be_added)
    db.add(new_admin_users)
    db.commit()
    db.refresh(new_admin_users)
    admin_users_inserted_record = new_admin_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"admin_users_inserted_record": admin_users_inserted_record},
    }
    return res


async def put_admin_users_id(db: Session, raw_data: schemas.PutAdminUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    is_active: int = raw_data.is_active
    last_login: str = raw_data.last_login
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.AdminUsers)
    query = query.filter(and_(models.AdminUsers.id == id))
    admin_users_edited_record = query.first()

    if admin_users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "is_active": is_active,
            "created_at": created_at,
            "last_login": last_login,
            "updated_at": updated_at,
            "password_hash": password_hash,
        }.items():
            setattr(admin_users_edited_record, key, value)

        db.commit()
        db.refresh(admin_users_edited_record)

        admin_users_edited_record = (
            admin_users_edited_record.to_dict()
            if hasattr(admin_users_edited_record, "to_dict")
            else vars(admin_users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"admin_users_edited_record": admin_users_edited_record},
    }
    return res


async def delete_admin_users_id(db: Session, id: int):

    query = db.query(models.AdminUsers)
    query = query.filter(and_(models.AdminUsers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        admin_users_deleted = record_to_delete.to_dict()
    else:
        admin_users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"admin_users_deleted": admin_users_deleted},
    }
    return res


async def get_system_configs(db: Session):

    query = db.query(models.SystemConfigs)

    system_configs_all = query.all()
    system_configs_all = (
        [new_data.to_dict() for new_data in system_configs_all]
        if system_configs_all
        else system_configs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"system_configs_all": system_configs_all},
    }
    return res


async def get_email_dispatch_logs(db: Session):

    query = db.query(models.EmailDispatchLogs)

    email_dispatch_logs_all = query.all()
    email_dispatch_logs_all = (
        [new_data.to_dict() for new_data in email_dispatch_logs_all]
        if email_dispatch_logs_all
        else email_dispatch_logs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"email_dispatch_logs_all": email_dispatch_logs_all},
    }
    return res


async def get_waitlist_users(db: Session):

    query = db.query(models.WaitlistUsers)

    waitlist_users_all = query.all()
    waitlist_users_all = (
        [new_data.to_dict() for new_data in waitlist_users_all]
        if waitlist_users_all
        else waitlist_users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"waitlist_users_all": waitlist_users_all},
    }
    return res


async def get_admin_users(db: Session):

    query = db.query(models.AdminUsers)

    admin_users_all = query.all()
    admin_users_all = (
        [new_data.to_dict() for new_data in admin_users_all]
        if admin_users_all
        else admin_users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"admin_users_all": admin_users_all},
    }
    return res


async def get_email_dispatch_logs_id(db: Session, id: int):

    query = db.query(models.EmailDispatchLogs)
    query = query.filter(and_(models.EmailDispatchLogs.id == id))

    email_dispatch_logs_one = query.first()

    email_dispatch_logs_one = (
        (
            email_dispatch_logs_one.to_dict()
            if hasattr(email_dispatch_logs_one, "to_dict")
            else vars(email_dispatch_logs_one)
        )
        if email_dispatch_logs_one
        else email_dispatch_logs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"email_dispatch_logs_one": email_dispatch_logs_one},
    }
    return res


async def delete_email_dispatch_logs_id(db: Session, id: int):

    query = db.query(models.EmailDispatchLogs)
    query = query.filter(and_(models.EmailDispatchLogs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        email_dispatch_logs_deleted = record_to_delete.to_dict()
    else:
        email_dispatch_logs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"email_dispatch_logs_deleted": email_dispatch_logs_deleted},
    }
    return res
