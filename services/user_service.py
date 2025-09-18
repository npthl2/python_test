from typing import List, Optional
from fastapi import HTTPException
from repositories.user_repository import UserRepository
from models.user import User, UserCreate, UserUpdate


class UserService:
    """
    사용자 관련 비즈니스 로직을 담당하는 서비스 계층 (Service Layer Pattern)
    데이터 검증, 비즈니스 규칙 적용, 트랜잭션 관리 등을 처리합니다.
    """
    
    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    async def create_user(self, user_data: UserCreate) -> User:
        """
        새 사용자를 생성합니다.
        비즈니스 규칙: 이메일 중복 불가
        """
        # 비즈니스 로직: 이메일 중복 검사
        existing_user = await self.user_repository.get_user_by_email(user_data.email)
        if existing_user:
            raise HTTPException(
                status_code=400,
                detail="이미 존재하는 이메일입니다."
            )
        
        # 비즈니스 로직: 패스워드 해싱 (실제 환경에서)
        # 교육용으로 패스워드는 저장하지 않습니다
        # hashed_password = hash_password(user_data.password)
        
        return await self.user_repository.create_user(user_data)

    async def get_user_by_id(self, user_id: int) -> User:
        """
        ID로 사용자를 조회합니다.
        비즈니스 규칙: 존재하지 않는 사용자는 404 에러
        """
        user = await self.user_repository.get_user_by_id(user_id)
        if not user:
            raise HTTPException(
                status_code=404,
                detail="사용자를 찾을 수 없습니다."
            )
        return user

    async def get_all_users(self) -> List[User]:
        """
        모든 사용자를 조회합니다.
        비즈니스 로직: 권한 검사 등을 수행할 수 있습니다.
        """
        # 실제 환경에서는 권한 검사, 페이징 등을 처리합니다
        # if not current_user.has_permission("read_all_users"):
        #     raise HTTPException(403, "권한이 없습니다.")
        
        return await self.user_repository.get_all_users()

    async def update_user(self, user_id: int, update_data: UserUpdate) -> User:
        """
        사용자 정보를 업데이트합니다.
        비즈니스 규칙: 이메일 변경 시 중복 검사
        """
        # 사용자 존재 확인
        existing_user = await self.user_repository.get_user_by_id(user_id)
        if not existing_user:
            raise HTTPException(
                status_code=404,
                detail="사용자를 찾을 수 없습니다."
            )
        
        # 이메일 변경 시 중복 검사
        if update_data.email and update_data.email != existing_user.email:
            email_duplicate = await self.user_repository.get_user_by_email(update_data.email)
            if email_duplicate:
                raise HTTPException(
                    status_code=400,
                    detail="이미 존재하는 이메일입니다."
                )
        
        # 비즈니스 로직: 나이 검증
        if update_data.age is not None and update_data.age < 0:
            raise HTTPException(
                status_code=400,
                detail="나이는 0 이상이어야 합니다."
            )
        
        updated_user = await self.user_repository.update_user(user_id, update_data)
        if not updated_user:
            raise HTTPException(
                status_code=500,
                detail="사용자 업데이트에 실패했습니다."
            )
        
        return updated_user

    async def delete_user(self, user_id: int) -> None:
        """
        사용자를 삭제합니다.
        비즈니스 규칙: 관리자는 삭제할 수 없음 등의 로직을 추가할 수 있습니다.
        """
        # 사용자 존재 확인
        existing_user = await self.user_repository.get_user_by_id(user_id)
        if not existing_user:
            raise HTTPException(
                status_code=404,
                detail="사용자를 찾을 수 없습니다."
            )
        
        # 비즈니스 로직: 관리자 계정 삭제 방지 (예시)
        # if existing_user.role == "admin":
        #     raise HTTPException(
        #         status_code=400,
        #         detail="관리자 계정은 삭제할 수 없습니다."
        #     )
        
        success = await self.user_repository.delete_user(user_id)
        if not success:
            raise HTTPException(
                status_code=500,
                detail="사용자 삭제에 실패했습니다."
            )

    async def search_users_by_name(self, name_query: str) -> List[User]:
        """
        이름으로 사용자를 검색합니다.
        비즈니스 로직: 검색어 길이 검증, 결과 제한 등
        """
        if len(name_query.strip()) < 2:
            raise HTTPException(
                status_code=400,
                detail="검색어는 최소 2자 이상이어야 합니다."
            )
        
        # 실제 환경에서는 Repository에 검색 메서드를 추가하겠지만,
        # 여기서는 간단히 구현합니다
        all_users = await self.user_repository.get_all_users()
        matching_users = [
            user for user in all_users
            if name_query.lower() in user.name.lower()
        ]
        
        return matching_users
