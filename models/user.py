from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class UserBase(BaseModel):
    """사용자 기본 정보 모델"""
    name: str = Field(..., min_length=2, max_length=50, description="사용자 이름")
    email: str = Field(..., description="이메일 주소")
    age: Optional[int] = Field(None, ge=0, le=150, description="나이")


class UserCreate(UserBase):
    """사용자 생성용 모델"""
    password: str = Field(..., min_length=8, description="비밀번호")


class UserUpdate(BaseModel):
    """사용자 업데이트용 모델"""
    name: Optional[str] = Field(None, min_length=2, max_length=50)
    email: Optional[str] = None
    age: Optional[int] = Field(None, ge=0, le=150)


class User(UserBase):
    """사용자 응답용 모델 (DB에서 조회된 데이터)"""
    id: int = Field(..., description="사용자 ID")
    created_at: datetime = Field(..., description="생성 시간")
    updated_at: Optional[datetime] = Field(None, description="수정 시간")

    class Config:
        from_attributes = True  # ORM 모델과의 호환성을 위해
