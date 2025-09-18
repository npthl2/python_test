from fastapi import APIRouter, Depends, HTTPException, Query
from typing import List, Optional
from services.user_service import UserService
from repositories.user_repository import UserRepository
from models.user import User, UserCreate, UserUpdate


# 라우터 인스턴스 생성
router = APIRouter(
    prefix="/users",
    tags=["users"],
    responses={404: {"description": "Not found"}}
)


# 의존성 주입을 위한 함수들
def get_user_repository() -> UserRepository:
    """UserRepository 인스턴스를 반환하는 의존성 함수"""
    return UserRepository()


def get_user_service(
    user_repository: UserRepository = Depends(get_user_repository)
) -> UserService:
    """UserService 인스턴스를 반환하는 의존성 함수"""
    return UserService(user_repository)


# API 엔드포인트들
@router.post("/", response_model=User, status_code=201)
async def create_user(
    user_data: UserCreate,
    user_service: UserService = Depends(get_user_service)
):
    """
    새 사용자를 생성합니다.
    
    - **name**: 사용자 이름 (2-50자)
    - **email**: 이메일 주소 (고유값)
    - **age**: 나이 (선택사항, 0-150)
    - **password**: 비밀번호 (8자 이상)
    """
    return await user_service.create_user(user_data)


@router.get("/", response_model=List[User])
async def get_all_users(
    user_service: UserService = Depends(get_user_service)
):
    """
    모든 사용자 목록을 조회합니다.
    
    실제 프로덕션 환경에서는 페이징, 필터링, 정렬 등의 기능을 추가합니다.
    """
    return await user_service.get_all_users()


@router.get("/{user_id}", response_model=User)
async def get_user_by_id(
    user_id: int,
    user_service: UserService = Depends(get_user_service)
):
    """
    특정 ID의 사용자를 조회합니다.
    
    - **user_id**: 조회할 사용자의 ID
    """
    return await user_service.get_user_by_id(user_id)


@router.put("/{user_id}", response_model=User)
async def update_user(
    user_id: int,
    update_data: UserUpdate,
    user_service: UserService = Depends(get_user_service)
):
    """
    사용자 정보를 업데이트합니다.
    
    - **user_id**: 업데이트할 사용자의 ID
    - **name**: 변경할 이름 (선택사항)
    - **email**: 변경할 이메일 (선택사항, 고유값)
    - **age**: 변경할 나이 (선택사항)
    """
    return await user_service.update_user(user_id, update_data)


@router.delete("/{user_id}", status_code=204)
async def delete_user(
    user_id: int,
    user_service: UserService = Depends(get_user_service)
):
    """
    사용자를 삭제합니다.
    
    - **user_id**: 삭제할 사용자의 ID
    """
    await user_service.delete_user(user_id)


@router.get("/search/", response_model=List[User])
async def search_users(
    q: str = Query(..., min_length=2, description="검색할 이름 (최소 2자)"),
    user_service: UserService = Depends(get_user_service)
):
    """
    이름으로 사용자를 검색합니다.
    
    - **q**: 검색어 (최소 2자)
    """
    return await user_service.search_users_by_name(q)


# 추가적인 API 엔드포인트 예시들
@router.get("/stats/count")
async def get_user_count(
    user_service: UserService = Depends(get_user_service)
):
    """
    총 사용자 수를 조회합니다.
    통계성 API의 예시입니다.
    """
    users = await user_service.get_all_users()
    return {"total_users": len(users)}


@router.get("/health")
async def health_check():
    """
    API 상태를 확인하는 헬스체크 엔드포인트입니다.
    실제 환경에서는 데이터베이스 연결 상태 등을 확인합니다.
    """
    return {
        "status": "healthy",
        "service": "user-api",
        "version": "1.0.0"
    }
