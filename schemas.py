from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Trends(BaseModel):
    keyword: Optional[str]=None
    rank: Optional[Union[int, float]]=None
    volume: Optional[Union[int, float]]=None
    is_live: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadTrends(BaseModel):
    keyword: Optional[str]=None
    rank: Optional[Union[int, float]]=None
    volume: Optional[Union[int, float]]=None
    is_live: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class TrendSnapshots(BaseModel):
    trend_id: Optional[Union[int, float]]=None
    volume: Optional[Union[int, float]]=None
    rank: Optional[Union[int, float]]=None
    recorded_at_dt: Optional[Any]=None


class ReadTrendSnapshots(BaseModel):
    trend_id: Optional[Union[int, float]]=None
    volume: Optional[Union[int, float]]=None
    rank: Optional[Union[int, float]]=None
    recorded_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Watchlists(BaseModel):
    user_id: Optional[Union[int, float]]=None
    keyword: Optional[str]=None
    threshold: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadWatchlists(BaseModel):
    user_id: Optional[Union[int, float]]=None
    keyword: Optional[str]=None
    threshold: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostTrends(BaseModel):
    keyword: Optional[str]=None
    rank: Optional[Union[int, float]]=None
    volume: Optional[Union[int, float]]=None
    is_live: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTrendsId(BaseModel):
    id: Union[int, float] = Field(...)
    keyword: Optional[str]=None
    rank: Optional[Union[int, float]]=None
    volume: Optional[Union[int, float]]=None
    is_live: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostWatchlists(BaseModel):
    user_id: Optional[Union[int, float]]=None
    keyword: Optional[str]=None
    threshold: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutWatchlistsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    keyword: Optional[str]=None
    threshold: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTrendSnapshots(BaseModel):
    trend_id: Optional[Union[int, float]]=None
    volume: Optional[Union[int, float]]=None
    rank: Optional[Union[int, float]]=None
    recorded_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTrendSnapshotsId(BaseModel):
    id: Union[int, float] = Field(...)
    trend_id: Optional[Union[int, float]]=None
    volume: Optional[Union[int, float]]=None
    rank: Optional[Union[int, float]]=None
    recorded_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetTrendsIdQueryParams(BaseModel):
    """Query parameter validation for get_trends_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTrendsIdQueryParams(BaseModel):
    """Query parameter validation for delete_trends_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetWatchlistsIdQueryParams(BaseModel):
    """Query parameter validation for get_watchlists_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteWatchlistsIdQueryParams(BaseModel):
    """Query parameter validation for delete_watchlists_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTrendSnapshotsIdQueryParams(BaseModel):
    """Query parameter validation for get_trend_snapshots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTrendSnapshotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_trend_snapshots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
