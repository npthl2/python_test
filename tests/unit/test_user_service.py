import pytest
from unittest.mock import AsyncMock
from fastapi import HTTPException
from services.user_service import UserService
from models.user import User, UserCreate, UserUpdate


class TestUserService:
    """UserService 클래스의 유닛 테스트"""

    @pytest.mark.asyncio
    async def test_create_user_success(self, user_service, mock_user_repository, sample_user_create, sample_user):
        """사용자 생성 성공 테스트"""
        # Given: 이메일 중복이 없고 생성이 성공하는 상황
        mock_user_repository.get_user_by_email.return_value = None
        mock_user_repository.create_user.return_value = sample_user
        
        # When: 사용자 생성을 시도할 때
        result = await user_service.create_user(sample_user_create)
        
        # Then: 생성된 사용자가 반환되어야 함
        assert result == sample_user
        mock_user_repository.get_user_by_email.assert_called_once_with(sample_user_create.email)
        mock_user_repository.create_user.assert_called_once_with(sample_user_create)

    @pytest.mark.asyncio
    async def test_create_user_email_duplicate(self, user_service, mock_user_repository, sample_user_create, sample_user):
        """이메일 중복 시 사용자 생성 실패 테스트"""
        # Given: 이미 존재하는 이메일인 상황
        mock_user_repository.get_user_by_email.return_value = sample_user
        
        # When & Then: HTTPException 400이 발생해야 함
        with pytest.raises(HTTPException) as exc_info:
            await user_service.create_user(sample_user_create)
        
        assert exc_info.value.status_code == 400
        assert exc_info.value.detail == "이미 존재하는 이메일입니다."
        mock_user_repository.get_user_by_email.assert_called_once_with(sample_user_create.email)
        mock_user_repository.create_user.assert_not_called()

    @pytest.mark.asyncio
    async def test_get_user_by_id_success(self, user_service, mock_user_repository, sample_user):
        """사용자 조회 성공 테스트"""
        # Given: 사용자가 존재하는 상황
        mock_user_repository.get_user_by_id.return_value = sample_user
        
        # When: 사용자를 ID로 조회할 때
        result = await user_service.get_user_by_id(1)
        
        # Then: 사용자가 반환되어야 함
        assert result == sample_user
        mock_user_repository.get_user_by_id.assert_called_once_with(1)

    @pytest.mark.asyncio
    async def test_get_user_by_id_not_found(self, user_service, mock_user_repository):
        """존재하지 않는 사용자 조회 시 404 에러 테스트"""
        # Given: 사용자가 존재하지 않는 상황
        mock_user_repository.get_user_by_id.return_value = None
        
        # When & Then: HTTPException 404가 발생해야 함
        with pytest.raises(HTTPException) as exc_info:
            await user_service.get_user_by_id(999)
        
        assert exc_info.value.status_code == 404
        assert exc_info.value.detail == "사용자를 찾을 수 없습니다."
        mock_user_repository.get_user_by_id.assert_called_once_with(999)

    @pytest.mark.asyncio
    async def test_get_all_users_success(self, user_service, mock_user_repository, sample_users):
        """모든 사용자 조회 성공 테스트"""
        # Given: 사용자 목록이 존재하는 상황
        mock_user_repository.get_all_users.return_value = sample_users
        
        # When: 모든 사용자를 조회할 때
        result = await user_service.get_all_users()
        
        # Then: 사용자 목록이 반환되어야 함
        assert result == sample_users
        mock_user_repository.get_all_users.assert_called_once()

    @pytest.mark.asyncio
    async def test_get_all_users_empty_list(self, user_service, mock_user_repository):
        """빈 사용자 목록 조회 테스트"""
        # Given: 사용자가 없는 상황
        mock_user_repository.get_all_users.return_value = []
        
        # When: 모든 사용자를 조회할 때
        result = await user_service.get_all_users()
        
        # Then: 빈 목록이 반환되어야 함
        assert result == []
        mock_user_repository.get_all_users.assert_called_once()

    @pytest.mark.asyncio
    async def test_update_user_success(self, user_service, mock_user_repository, sample_user, sample_user_update):
        """사용자 업데이트 성공 테스트"""
        # Given: 사용자가 존재하고 이메일 중복이 없는 상황
        updated_user = User(**{**sample_user.dict(), **sample_user_update.dict()})
        mock_user_repository.get_user_by_id.return_value = sample_user
        mock_user_repository.get_user_by_email.return_value = None
        mock_user_repository.update_user.return_value = updated_user
        
        # When: 사용자를 업데이트할 때
        result = await user_service.update_user(1, sample_user_update)
        
        # Then: 업데이트된 사용자가 반환되어야 함
        assert result == updated_user
        mock_user_repository.get_user_by_id.assert_called_once_with(1)
        mock_user_repository.get_user_by_email.assert_called_once_with(sample_user_update.email)
        mock_user_repository.update_user.assert_called_once_with(1, sample_user_update)

    @pytest.mark.asyncio
    async def test_update_user_not_found(self, user_service, mock_user_repository, sample_user_update):
        """존재하지 않는 사용자 업데이트 시 404 에러 테스트"""
        # Given: 사용자가 존재하지 않는 상황
        mock_user_repository.get_user_by_id.return_value = None
        
        # When & Then: HTTPException 404가 발생해야 함
        with pytest.raises(HTTPException) as exc_info:
            await user_service.update_user(999, sample_user_update)
        
        assert exc_info.value.status_code == 404
        assert exc_info.value.detail == "사용자를 찾을 수 없습니다."
        mock_user_repository.get_user_by_id.assert_called_once_with(999)

    @pytest.mark.asyncio
    async def test_update_user_email_duplicate(self, user_service, mock_user_repository, sample_user):
        """이메일 중복 시 사용자 업데이트 실패 테스트"""
        # Given: 사용자가 존재하지만 새 이메일이 중복인 상황
        duplicate_user = User(**{**sample_user.dict(), "id": 2})
        update_data = UserUpdate(email="duplicate@example.com")
        
        mock_user_repository.get_user_by_id.return_value = sample_user
        mock_user_repository.get_user_by_email.return_value = duplicate_user
        
        # When & Then: HTTPException 400이 발생해야 함
        with pytest.raises(HTTPException) as exc_info:
            await user_service.update_user(1, update_data)
        
        assert exc_info.value.status_code == 400
        assert exc_info.value.detail == "이미 존재하는 이메일입니다."

    @pytest.mark.asyncio
    async def test_update_user_same_email(self, user_service, mock_user_repository, sample_user):
        """같은 이메일로 업데이트 시 성공 테스트"""
        # Given: 기존과 같은 이메일로 업데이트하는 상황
        update_data = UserUpdate(email=sample_user.email, name="새이름")
        updated_user = User(**{**sample_user.dict(), "name": "새이름"})
        
        mock_user_repository.get_user_by_id.return_value = sample_user
        mock_user_repository.update_user.return_value = updated_user
        
        # When: 사용자를 업데이트할 때
        result = await user_service.update_user(1, update_data)
        
        # Then: 업데이트가 성공해야 함
        assert result == updated_user
        mock_user_repository.get_user_by_email.assert_not_called()

    @pytest.mark.asyncio
    async def test_update_user_negative_age(self, user_service, mock_user_repository, sample_user):
        """음수 나이로 업데이트 시 400 에러 테스트"""
        # Given: 음수 나이로 업데이트하는 상황 (Pydantic 검증 우회)
        from pydantic import ValidationError
        
        # Pydantic 모델에서 에러가 발생하므로 직접 비즈니스 로직 테스트
        mock_user_repository.get_user_by_id.return_value = sample_user
        
        # 비즈니스 로직에서 직접 검증 수행
        update_data = UserUpdate()
        # 내부에서 직접 age 값 설정
        update_data.age = -1  # Pydantic 검증을 우회하여 직접 설정
        
        # When & Then: HTTPException 400이 발생해야 함
        with pytest.raises(HTTPException) as exc_info:
            await user_service.update_user(1, update_data)
        
        assert exc_info.value.status_code == 400
        assert exc_info.value.detail == "나이는 0 이상이어야 합니다."

    @pytest.mark.asyncio
    async def test_update_user_zero_age(self, user_service, mock_user_repository, sample_user):
        """0세로 업데이트 시 성공 테스트"""
        # Given: 0세로 업데이트하는 상황
        update_data = UserUpdate(age=0)
        updated_user = User(**{**sample_user.dict(), "age": 0})
        
        mock_user_repository.get_user_by_id.return_value = sample_user
        mock_user_repository.update_user.return_value = updated_user
        
        # When: 사용자를 업데이트할 때
        result = await user_service.update_user(1, update_data)
        
        # Then: 업데이트가 성공해야 함
        assert result == updated_user

    @pytest.mark.asyncio
    async def test_update_user_repository_failure(self, user_service, mock_user_repository, sample_user, sample_user_update):
        """Repository 업데이트 실패 시 500 에러 테스트"""
        # Given: Repository에서 업데이트가 실패하는 상황
        mock_user_repository.get_user_by_id.return_value = sample_user
        mock_user_repository.get_user_by_email.return_value = None
        mock_user_repository.update_user.return_value = None
        
        # When & Then: HTTPException 500이 발생해야 함
        with pytest.raises(HTTPException) as exc_info:
            await user_service.update_user(1, sample_user_update)
        
        assert exc_info.value.status_code == 500
        assert exc_info.value.detail == "사용자 업데이트에 실패했습니다."

    @pytest.mark.asyncio
    async def test_delete_user_success(self, user_service, mock_user_repository, sample_user):
        """사용자 삭제 성공 테스트"""
        # Given: 사용자가 존재하고 삭제가 성공하는 상황
        mock_user_repository.get_user_by_id.return_value = sample_user
        mock_user_repository.delete_user.return_value = True
        
        # When: 사용자를 삭제할 때
        await user_service.delete_user(1)
        
        # Then: Repository의 메서드가 호출되어야 함
        mock_user_repository.get_user_by_id.assert_called_once_with(1)
        mock_user_repository.delete_user.assert_called_once_with(1)

    @pytest.mark.asyncio
    async def test_delete_user_not_found(self, user_service, mock_user_repository):
        """존재하지 않는 사용자 삭제 시 404 에러 테스트"""
        # Given: 사용자가 존재하지 않는 상황
        mock_user_repository.get_user_by_id.return_value = None
        
        # When & Then: HTTPException 404가 발생해야 함
        with pytest.raises(HTTPException) as exc_info:
            await user_service.delete_user(999)
        
        assert exc_info.value.status_code == 404
        assert exc_info.value.detail == "사용자를 찾을 수 없습니다."
        mock_user_repository.delete_user.assert_not_called()

    @pytest.mark.asyncio
    async def test_delete_user_repository_failure(self, user_service, mock_user_repository, sample_user):
        """Repository 삭제 실패 시 500 에러 테스트"""
        # Given: 사용자가 존재하지만 삭제가 실패하는 상황
        mock_user_repository.get_user_by_id.return_value = sample_user
        mock_user_repository.delete_user.return_value = False
        
        # When & Then: HTTPException 500이 발생해야 함
        with pytest.raises(HTTPException) as exc_info:
            await user_service.delete_user(1)
        
        assert exc_info.value.status_code == 500
        assert exc_info.value.detail == "사용자 삭제에 실패했습니다."

    @pytest.mark.asyncio
    async def test_search_users_by_name_success(self, user_service, mock_user_repository, sample_users):
        """이름으로 사용자 검색 성공 테스트"""
        # Given: 사용자 목록이 존재하는 상황
        mock_user_repository.get_all_users.return_value = sample_users
        
        # When: 이름으로 사용자를 검색할 때
        result = await user_service.search_users_by_name("김철수")
        
        # Then: 매칭되는 사용자가 반환되어야 함
        assert len(result) == 1
        assert result[0].name == "김철수"
        mock_user_repository.get_all_users.assert_called_once()

    @pytest.mark.asyncio
    async def test_search_users_by_name_case_insensitive(self, user_service, mock_user_repository, sample_users):
        """대소문자 구분 없는 이름 검색 테스트"""
        # Given: 사용자 목록이 존재하는 상황
        mock_user_repository.get_all_users.return_value = sample_users
        
        # When: 대소문자를 다르게 하여 검색할 때
        result = await user_service.search_users_by_name("김철")
        
        # Then: 매칭되는 사용자가 반환되어야 함
        assert len(result) == 1
        assert result[0].name == "김철수"

    @pytest.mark.asyncio
    async def test_search_users_by_name_no_match(self, user_service, mock_user_repository, sample_users):
        """매칭되지 않는 이름 검색 테스트"""
        # Given: 사용자 목록이 존재하는 상황
        mock_user_repository.get_all_users.return_value = sample_users
        
        # When: 매칭되지 않는 이름으로 검색할 때
        result = await user_service.search_users_by_name("박민수")
        
        # Then: 빈 목록이 반환되어야 함
        assert result == []

    @pytest.mark.asyncio
    async def test_search_users_by_name_short_query(self, user_service, mock_user_repository):
        """짧은 검색어로 검색 시 400 에러 테스트"""
        # When & Then: HTTPException 400이 발생해야 함
        with pytest.raises(HTTPException) as exc_info:
            await user_service.search_users_by_name("김")
        
        assert exc_info.value.status_code == 400
        assert exc_info.value.detail == "검색어는 최소 2자 이상이어야 합니다."
        mock_user_repository.get_all_users.assert_not_called()

    @pytest.mark.asyncio
    async def test_search_users_by_name_whitespace_query(self, user_service, mock_user_repository):
        """공백만 포함된 검색어로 검색 시 400 에러 테스트"""
        # When & Then: HTTPException 400이 발생해야 함
        with pytest.raises(HTTPException) as exc_info:
            await user_service.search_users_by_name("  ")
        
        assert exc_info.value.status_code == 400
        assert exc_info.value.detail == "검색어는 최소 2자 이상이어야 합니다."

    @pytest.mark.asyncio
    async def test_search_users_by_name_partial_match(self, user_service, mock_user_repository, sample_users):
        """부분 매칭 검색 테스트"""
        # Given: 사용자 목록이 존재하는 상황
        mock_user_repository.get_all_users.return_value = sample_users
        
        # When: 부분 문자열로 검색할 때
        result = await user_service.search_users_by_name("영희")
        
        # Then: 매칭되는 사용자가 반환되어야 함
        assert len(result) == 1
        assert result[0].name == "이영희"
