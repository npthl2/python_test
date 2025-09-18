# 유닛 테스트 코드 작성 가이드

이 문서는 Python pytest를 사용한 유닛 테스트 작성 방법에 대한 포괄적인 가이드입니다.

## 📂 테스트 구조

```
tests/
├── conftest.py              # pytest 공통 설정 및 fixture
├── unit/                    # 유닛 테스트
│   ├── __init__.py
│   └── test_user_service.py # UserService 테스트
├── docs/                    # 테스트 관련 문서
│   └── unit_test_guide.md   # 이 문서
└── util/                    # 테스트 유틸리티
    └── __init__.py
```

## 🎯 유닛 테스트 원칙

### 1. FIRST 원칙
- **Fast**: 빠르게 실행되어야 함
- **Independent**: 테스트 간 독립성 유지
- **Repeatable**: 반복 실행 가능
- **Self-Validating**: 명확한 성공/실패 판단
- **Timely**: 적시에 작성

### 2. AAA 패턴
모든 테스트는 다음 구조를 따릅니다:

```python
async def test_example():
    # Arrange (Given): 테스트 데이터 및 환경 설정
    mock_repository = AsyncMock()
    service = UserService(mock_repository)
    
    # Act (When): 테스트할 동작 실행
    result = await service.some_method()
    
    # Assert (Then): 결과 검증
    assert result == expected_value
```

## 🧪 테스트 작성 방법

### 1. 기본 테스트 구조

```python
import pytest
from unittest.mock import AsyncMock
from fastapi import HTTPException

class TestUserService:
    """UserService 클래스의 유닛 테스트"""

    @pytest.mark.asyncio
    async def test_method_name_scenario(self, fixtures):
        # 테스트 구현
        pass
```

### 2. 테스트 네이밍 규칙

```python
# 패턴: test_[method_name]_[scenario]
test_create_user_success                # 성공 케이스
test_create_user_email_duplicate       # 실패 케이스
test_get_user_by_id_not_found         # 에지 케이스
```

### 3. Fixture 활용

```python
@pytest.fixture
def mock_user_repository():
    """UserRepository Mock 객체"""
    return AsyncMock(spec=UserRepository)

@pytest.fixture
def user_service(mock_user_repository):
    """UserService 인스턴스"""
    return UserService(mock_user_repository)

# 사용 예
async def test_example(user_service, mock_user_repository):
    # fixture를 매개변수로 받아 사용
    pass
```

### 4. Mock 사용 방법

```python
# Mock 반환값 설정
mock_repository.get_user_by_id.return_value = sample_user
mock_repository.create_user.return_value = None

# Mock 호출 검증
mock_repository.get_user_by_id.assert_called_once_with(1)
mock_repository.create_user.assert_not_called()
```

### 5. 예외 테스트

```python
# HTTPException 테스트
with pytest.raises(HTTPException) as exc_info:
    await service.some_method()

assert exc_info.value.status_code == 400
assert exc_info.value.detail == "예상 에러 메시지"
```

## 🎨 테스트 시나리오 설계

### 1. 성공 케이스 (Happy Path)
- 정상적인 입력으로 기대하는 결과를 얻는 경우
- 모든 public 메서드에 대해 최소 1개씩 작성

### 2. 실패 케이스 (Error Path)
- 비즈니스 규칙 위반 시의 동작
- 잘못된 입력에 대한 처리
- 외부 의존성 실패 상황

### 3. 엣지 케이스 (Edge Case)
- 경계값 테스트 (최소값, 최대값)
- null, 빈 문자열, 빈 리스트 등
- 예상치 못한 데이터 타입

### 예시: create_user 메서드 테스트 시나리오

```python
# 1. 성공 케이스
test_create_user_success

# 2. 실패 케이스  
test_create_user_email_duplicate

# 3. 엣지 케이스
test_create_user_with_minimum_age
test_create_user_with_maximum_age
```

## 🔧 Mock 전략

### 1. 의존성 분리
- 테스트 대상 클래스의 외부 의존성을 Mock으로 대체
- UserService → UserRepository를 Mock으로 대체

### 2. Mock 설정 방법

```python
# 성공 시나리오
mock_repository.method.return_value = expected_result

# 실패 시나리오  
mock_repository.method.return_value = None
mock_repository.method.side_effect = Exception("에러")

# 비동기 메서드
mock_repository.async_method = AsyncMock(return_value=result)
```

### 3. Mock 검증

```python
# 호출 횟수 검증
mock.assert_called_once()
mock.assert_called_once_with(arg1, arg2)
mock.assert_not_called()

# 호출 순서 검증 (필요 시)
assert mock.call_args_list == [call(arg1), call(arg2)]
```

## 📊 커버리지 관리

### 1. 커버리지 측정
```bash
# 커버리지와 함께 테스트 실행
pytest --cov=services --cov-report=html

# 특정 커버리지 이상 요구
pytest --cov=services --cov-fail-under=70
```

### 2. 커버리지 향상 전략
- 모든 public 메서드 테스트
- 모든 분기문(if/else) 테스트
- 예외 처리 경로 테스트
- 다양한 입력값으로 테스트

### 3. 커버리지 보고서 확인
```bash
# 터미널에서 확인
pytest --cov=services --cov-report=term-missing

# HTML 보고서 생성
pytest --cov=services --cov-report=html
# coverage_html/index.html 파일 확인
```

## 🚨 일반적인 실수와 해결책

### 1. 테스트 간 의존성
```python
# ❌ 잘못된 예
class TestUserService:
    user_id = None
    
    def test_create_user(self):
        result = service.create_user(data)
        self.user_id = result.id  # 다른 테스트에 영향

    def test_get_user(self):
        result = service.get_user_by_id(self.user_id)  # 의존성 존재

# ✅ 올바른 예  
class TestUserService:
    def test_create_user(self):
        # 각 테스트마다 독립적인 데이터 사용
        pass
        
    def test_get_user(self):
        # fixture나 mock을 통해 독립적으로 구성
        pass
```

### 2. Mock 설정 누락
```python
# ❌ 잘못된 예
async def test_create_user_success(self, service, mock_repo):
    # mock_repo의 반환값을 설정하지 않음
    result = await service.create_user(data)  # None 반환될 수 있음

# ✅ 올바른 예
async def test_create_user_success(self, service, mock_repo):
    mock_repo.get_user_by_email.return_value = None
    mock_repo.create_user.return_value = expected_user
    result = await service.create_user(data)
```

### 3. 과도한 Mock 사용
```python
# ❌ 잘못된 예 - 테스트 대상까지 Mock
mock_service = Mock()
mock_service.create_user.return_value = user
result = mock_service.create_user(data)  # 실제로 테스트하는 것이 없음

# ✅ 올바른 예 - 의존성만 Mock
mock_repository = Mock()
real_service = UserService(mock_repository)
result = await real_service.create_user(data)  # 실제 서비스 로직 테스트
```

## 🛠️ 실행 및 디버깅

### 1. 테스트 실행 방법
```bash
# 모든 테스트 실행
pytest

# 특정 파일 테스트
pytest tests/unit/test_user_service.py

# 특정 테스트 메서드
pytest tests/unit/test_user_service.py::TestUserService::test_create_user_success

# 패턴 매칭으로 실행
pytest -k "create_user"
```

### 2. 디버깅
```bash
# 상세한 출력
pytest -v

# 실패한 테스트의 상세 정보
pytest -vvv

# 첫 번째 실패에서 중단
pytest -x

# 특정 개수만큼 실패 허용
pytest --maxfail=3
```

### 3. 테스트 출력 확인
```python
# print 출력 보기
pytest -s

# 테스트에서 print 사용
def test_debug():
    print("디버깅 정보")
    assert True
```

## 📋 체크리스트

테스트 작성 완료 전 다음 사항을 확인하세요:

- [ ] 모든 public 메서드에 대한 테스트 존재
- [ ] 성공 케이스와 실패 케이스 모두 테스트
- [ ] Mock 설정이 적절히 되어 있음
- [ ] 테스트 간 독립성 확보
- [ ] 의미있는 테스트 이름 사용
- [ ] AAA 패턴 준수
- [ ] 예외 상황에 대한 테스트 포함
- [ ] 커버리지 70% 이상 달성
- [ ] 모든 테스트가 통과함
