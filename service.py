from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import os
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_trends(request: Request, db: Session):

    query = db.query(models.Trends)

    trends_all = query.all()
    trends_all = (
        [new_data.to_dict() for new_data in trends_all] if trends_all else trends_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trends_all": trends_all},
    }
    return res


async def get_trends_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Trends)
    query = query.filter(and_(models.Trends.id == id))

    trends_one = query.first()

    trends_one = (
        (trends_one.to_dict() if hasattr(trends_one, "to_dict") else vars(trends_one))
        if trends_one
        else trends_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trends_one": trends_one},
    }
    return res


async def post_trends(
    request: Request,
    db: Session,
    raw_data: schemas.PostTrends,
):
    keyword: str = raw_data.keyword
    rank: Union[int, float] = raw_data.rank
    volume: Union[int, float] = raw_data.volume
    is_live: Union[int, float] = raw_data.is_live
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "rank": rank,
        "volume": volume,
        "is_live": is_live,
        "keyword": keyword,
        "created_at_dt": created_at_dt,
    }
    new_trends = models.Trends(**record_to_be_added)
    db.add(new_trends)
    db.commit()
    db.refresh(new_trends)
    trends_inserted_record = new_trends.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trends_inserted_record": trends_inserted_record},
    }
    return res


async def put_trends_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTrendsId,
):
    id: Union[int, float] = raw_data.id
    keyword: str = raw_data.keyword
    rank: Union[int, float] = raw_data.rank
    volume: Union[int, float] = raw_data.volume
    is_live: Union[int, float] = raw_data.is_live
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Trends)
    query = query.filter(and_(models.Trends.id == id))
    trends_edited_record = query.first()

    if trends_edited_record:
        for key, value in {
            "id": id,
            "rank": rank,
            "volume": volume,
            "is_live": is_live,
            "keyword": keyword,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(trends_edited_record, key, value)

        db.commit()

        db.refresh(trends_edited_record)

        trends_edited_record = (
            trends_edited_record.to_dict()
            if hasattr(trends_edited_record, "to_dict")
            else vars(trends_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trends_edited_record": trends_edited_record},
    }
    return res


async def get_users(request: Request, db: Session):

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


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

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


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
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


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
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


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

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


async def delete_trends_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Trends)
    query = query.filter(and_(models.Trends.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        trends_deleted = record_to_delete.to_dict()
    else:
        trends_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trends_deleted": trends_deleted},
    }
    return res


async def get_watchlists(request: Request, db: Session):

    query = db.query(models.Watchlists)

    watchlists_all = query.all()
    watchlists_all = (
        [new_data.to_dict() for new_data in watchlists_all]
        if watchlists_all
        else watchlists_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"watchlists_all": watchlists_all},
    }
    return res


async def get_watchlists_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Watchlists)
    query = query.filter(and_(models.Watchlists.id == id))

    watchlists_one = query.first()

    watchlists_one = (
        (
            watchlists_one.to_dict()
            if hasattr(watchlists_one, "to_dict")
            else vars(watchlists_one)
        )
        if watchlists_one
        else watchlists_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"watchlists_one": watchlists_one},
    }
    return res


async def post_watchlists(
    request: Request,
    db: Session,
    raw_data: schemas.PostWatchlists,
):
    user_id: Union[int, float] = raw_data.user_id
    keyword: str = raw_data.keyword
    threshold: Union[int, float] = raw_data.threshold
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "keyword": keyword,
        "user_id": user_id,
        "threshold": threshold,
        "created_at_dt": created_at_dt,
    }
    new_watchlists = models.Watchlists(**record_to_be_added)
    db.add(new_watchlists)
    db.commit()
    db.refresh(new_watchlists)
    watchlists_inserted_record = new_watchlists.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"watchlists_inserted_record": watchlists_inserted_record},
    }
    return res


async def put_watchlists_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutWatchlistsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    keyword: str = raw_data.keyword
    threshold: Union[int, float] = raw_data.threshold
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Watchlists)
    query = query.filter(and_(models.Watchlists.id == id))
    watchlists_edited_record = query.first()

    if watchlists_edited_record:
        for key, value in {
            "id": id,
            "keyword": keyword,
            "user_id": user_id,
            "threshold": threshold,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(watchlists_edited_record, key, value)

        db.commit()

        db.refresh(watchlists_edited_record)

        watchlists_edited_record = (
            watchlists_edited_record.to_dict()
            if hasattr(watchlists_edited_record, "to_dict")
            else vars(watchlists_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"watchlists_edited_record": watchlists_edited_record},
    }
    return res


async def delete_watchlists_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Watchlists)
    query = query.filter(and_(models.Watchlists.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        watchlists_deleted = record_to_delete.to_dict()
    else:
        watchlists_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"watchlists_deleted": watchlists_deleted},
    }
    return res


async def get_trend_snapshots(request: Request, db: Session):

    query = db.query(models.TrendSnapshots)

    trend_snapshots_all = query.all()
    trend_snapshots_all = (
        [new_data.to_dict() for new_data in trend_snapshots_all]
        if trend_snapshots_all
        else trend_snapshots_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trend_snapshots_all": trend_snapshots_all},
    }
    return res


async def get_trend_snapshots_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.TrendSnapshots)
    query = query.filter(and_(models.TrendSnapshots.id == id))

    trend_snapshots_one = query.first()

    trend_snapshots_one = (
        (
            trend_snapshots_one.to_dict()
            if hasattr(trend_snapshots_one, "to_dict")
            else vars(trend_snapshots_one)
        )
        if trend_snapshots_one
        else trend_snapshots_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trend_snapshots_one": trend_snapshots_one},
    }
    return res


async def post_trend_snapshots(
    request: Request,
    db: Session,
    raw_data: schemas.PostTrendSnapshots,
):
    trend_id: Union[int, float] = raw_data.trend_id
    volume: Union[int, float] = raw_data.volume
    rank: Union[int, float] = raw_data.rank
    recorded_at_dt: str = convert_to_datetime(raw_data.recorded_at_dt)

    record_to_be_added = {
        "rank": rank,
        "volume": volume,
        "trend_id": trend_id,
        "recorded_at_dt": recorded_at_dt,
    }
    new_trend_snapshots = models.TrendSnapshots(**record_to_be_added)
    db.add(new_trend_snapshots)
    db.commit()
    db.refresh(new_trend_snapshots)
    trend_snapshots_inserted_record = new_trend_snapshots.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trend_snapshots_inserted_record": trend_snapshots_inserted_record},
    }
    return res


async def put_trend_snapshots_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTrendSnapshotsId,
):
    id: Union[int, float] = raw_data.id
    trend_id: Union[int, float] = raw_data.trend_id
    volume: Union[int, float] = raw_data.volume
    rank: Union[int, float] = raw_data.rank
    recorded_at_dt: str = convert_to_datetime(raw_data.recorded_at_dt)

    query = db.query(models.TrendSnapshots)
    query = query.filter(and_(models.TrendSnapshots.id == id))
    trend_snapshots_edited_record = query.first()

    if trend_snapshots_edited_record:
        for key, value in {
            "id": id,
            "rank": rank,
            "volume": volume,
            "trend_id": trend_id,
            "recorded_at_dt": recorded_at_dt,
        }.items():
            setattr(trend_snapshots_edited_record, key, value)

        db.commit()

        db.refresh(trend_snapshots_edited_record)

        trend_snapshots_edited_record = (
            trend_snapshots_edited_record.to_dict()
            if hasattr(trend_snapshots_edited_record, "to_dict")
            else vars(trend_snapshots_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trend_snapshots_edited_record": trend_snapshots_edited_record},
    }
    return res


async def delete_trend_snapshots_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.TrendSnapshots)
    query = query.filter(and_(models.TrendSnapshots.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        trend_snapshots_deleted = record_to_delete.to_dict()
    else:
        trend_snapshots_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trend_snapshots_deleted": trend_snapshots_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request, db: Session
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJhbnNhcjQ1NDU3OEBnbWFpbC5jb20iLCAidXNlcl9pZCI6ICI3NDJlYzFiNWJjOWE0NDdmYjgzYWIyMzVhMDAzYmI4MyIsICJvcmdfaWQiOiAiTkEiLCAic3RhdGUiOiAic2lnbnVwIiwgInJvbGVfbmFtZSI6ICJOQSIsICJyb2xlX2lkIjogIk5BIiwgInBsYW5faWQiOiAiMTE0IiwgImFjY291bnRfdmVyaWZpZWQiOiAiMSIsICJhY2NvdW50X3N0YXR1cyI6ICIwIiwgInVzZXJfbmFtZSI6ICI3NDJlYzFiNWJjOWE0NDdmYjgzYWIyMzVhMDAzYmI4MyIsICJzaWdudXBfcXVlc3Rpb24iOiAwLCAidG9rZW5fbGltaXQiOiBudWxsLCAidG9rZW5fdHlwZSI6ICJhY2Nlc3MiLCAiZXhwIjogMTc3ODM1NDU4MiwgImV4cGlyeV90aW1lIjogMTc3ODM1NDU4Mn2OfTmcyrEptGqB4yXz-2uMVBcJA3tKp3ponNH8qM-UpdYXxfDMdBwtCHJxJ70Ebyandf4dQRv5p07XD_IB2ecJ",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://cc1fbde45ead-in-south-01.mayson.dev/sigma/api/v1/sso/auth/google/login?collection_id=coll_b55cd3d199554b98a5d87ac834d65c5d",
                    headers=headers,
                )

            res.raise_for_status()

            try:
                response_obj = dict(res.json())
                final_url = response_obj.get("value")
                return final_url
            except Exception as e:
                return f"https://mayson.dev/not-found?reason={str(e)}"

        return RedirectResponse(url=await google_login())
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash_mayson = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash_mayson)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """Bd8A5XhoyWLKej4J657H1swWPASqRUvRYagbfJUoAMg="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request, db: Session
):

    user_identity: str = "i"

    user_password: str = "top_secret_area_51"

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(user_password)

    # get user email from request

    try:
        param_obj = dict(request.query_params)

        not_found_page = "https://mayson.dev/not-found"
        user_identity = param_obj.get(
            "user_email", "no-user-identity-received-from-backend"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))
    has_a_record = query.count() > 0

    if has_a_record:
        pass

    else:

        record_to_be_added = {"email": user_identity, "password": encrypt_pass}
        new_users = models.Users(**record_to_be_added)
        db.add(new_users)
        db.commit()
        db.refresh(new_users)
        post_user_record = new_users.to_dict()

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """Bd8A5XhoyWLKej4J657H1swWPASqRUvRYagbfJUoAMg="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    # define client

    try:
        request_token = generated_jwt or "no-generated-jwt"
        request_provider = param_obj.get("provider", "no-provider-from-backend")
        final_url = f'{param_obj.get("frontend-redirect", not_found_page)}?token={request_token}&provider={request_provider}'

        return RedirectResponse(url=final_url)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_me(request: Request, db: Session):

    # get auth header

    try:
        auth_header = request.headers.get("authorization").replace("Bearer ", "")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    import jwt

    try:
        user_profile = jwt.decode(
            auth_header,
            """Bd8A5XhoyWLKej4J657H1swWPASqRUvRYagbfJUoAMg=""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    # profile_data = user_profile["data"]

    try:
        profile_data = user_profile["data"]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"user_profile": profile_data},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res
