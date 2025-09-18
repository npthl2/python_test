import pytest
from unittest.mock import AsyncMock
from datetime import datetime
from services.user_service import UserService
from repositories.user_repository import UserRepository
from models.user import User, UserCreate, UserUpdate


@pytest.fixture
def mock_user_repository():
    """UserRepository의 Mock 객체를 제공하는 fixture"""
    return AsyncMock(spec=UserRepository)


@pytest.fixture
def user_service(mock_user_repository):
    """UserService 인스턴스를 제공하는 fixture"""
    return UserService(mock_user_repository)


@pytest.fixture
def sample_user():
    """테스트용 샘플 사용자 데이터"""
    return User(
        id=1,
        name="김철수",
        email="chulsu@example.com",
        age=25,
        created_at=datetime(2024, 1, 1, 10, 0, 0),
        updated_at=None
    )


@pytest.fixture
def sample_user_create():
    """테스트용 사용자 생성 데이터"""
    return UserCreate(
        name="김철수",
        email="chulsu@example.com", 
        age=25,
        password="password123"
    )


@pytest.fixture
def sample_user_update():
    """테스트용 사용자 업데이트 데이터"""
    return UserUpdate(
        name="김철수_수정",
        email="chulsu_updated@example.com",
        age=26
    )


@pytest.fixture
def sample_users():
    """테스트용 사용자 목록 데이터"""
    return [
        User(
            id=1,
            name="김철수",
            email="chulsu@example.com",
            age=25,
            created_at=datetime(2024, 1, 1, 10, 0, 0),
            updated_at=None
        ),
        User(
            id=2,
            name="이영희",
            email="younghee@example.com",
            age=30,
            created_at=datetime(2024, 1, 2, 11, 0, 0),
            updated_at=None
        )
    ]
