# 파이썬 FastAPI 사용자 관리 API

이 프로젝트는 FastAPI를 사용한 사용자 관리 RESTful API와 pytest를 활용한 포괄적인 테스트 구현을 제공합니다.

## 🏗️ 프로젝트 구조

```
python_test/
├── main.py                 # FastAPI 애플리케이션 진입점
├── pyproject.toml         # 프로젝트 설정 파일 (pytest 포함)
├── requirements.txt        # 프로젝트 의존성
├── models/                 # 데이터 모델 정의
│   ├── __init__.py
│   └── user.py
├── repositories/           # 데이터 접근 계층 (Repository Pattern)
│   ├── __init__.py
│   └── user_repository.py
├── services/              # 비즈니스 로직 계층 (Service Layer Pattern)
│   ├── __init__.py
│   └── user_service.py
├── routers/               # API 라우터 (Controller Layer)
│   ├── __init__.py
│   └── user_router.py
└── tests/                 # 테스트 코드
    ├── conftest.py        # pytest fixture 및 설정
    ├── unit/              # 단위 테스트
    │   ├── __init__.py
    │   └── test_user_service.py
    ├── docs/              # 테스트 관련 문서
    │   ├── unit_test_guide.md
    │   └── test_environment_setup.md
    └── util/              # 테스트 유틸리티
        └── __init__.py
```

## 🎯 사용된 디자인 패턴

### 1. Repository Pattern
- **목적**: 데이터 접근 로직을 분리하여 테스트 가능성을 높임
- **파일**: `repositories/user_repository.py`
- **특징**: 실제 DB 대신 메모리 기반 가짜 데이터 사용

### 2. Service Layer Pattern
- **목적**: 비즈니스 로직을 캡슐화하고 재사용성 향상
- **파일**: `services/user_service.py`
- **특징**: Repository를 주입받아 사용하는 의존성 주입 패턴

### 3. Dependency Injection Pattern
- **목적**: 의존성을 외부에서 주입하여 테스트 시 Mock 객체 사용 가능
- **적용**: FastAPI의 `Depends` 기능 활용

## 🚀 빠른 시작

### 스크립트를 사용한 간편 실행

#### 1. 쉘 스크립트 (macOS/Linux)
```bash
# 도움말 보기
./scripts.sh help

# 의존성 설치
./scripts.sh install

# 개발 서버 실행 (Hot Reload)
./scripts.sh dev

# 테스트 실행
./scripts.sh test

# 테스트 + HTML 커버리지 리포트
./scripts.sh test-html
```

#### 2. Makefile (모든 플랫폼)
```bash
# 도움말 보기
make help

# 의존성 설치
make install

# 개발 서버 실행
make dev

# 테스트 실행
make test

# 테스트 + 커버리지
make test-cov
```

#### 3. Windows 배치 파일
```batch
# 도움말 보기
scripts.bat help

# 의존성 설치  
scripts.bat install

# 개발 서버 실행
scripts.bat dev

# 테스트 실행
scripts.bat test
```

### 수동 실행 방법

#### 1. 의존성 설치
```bash
pip install -r requirements.txt
```

#### 2. 애플리케이션 실행
```bash
# 개발 서버 (Hot Reload)
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# 프로덕션 서버
python main.py
```

#### 3. API 문서 확인
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 📋 API 엔드포인트

| 메소드 | 엔드포인트 | 설명 |
|--------|------------|------|
| GET | `/` | API 정보 조회 |
| GET | `/health` | 헬스체크 |
| POST | `/api/v1/users/` | 사용자 생성 |
| GET | `/api/v1/users/` | 모든 사용자 조회 |
| GET | `/api/v1/users/{id}` | 특정 사용자 조회 |
| PUT | `/api/v1/users/{id}` | 사용자 정보 수정 |
| DELETE | `/api/v1/users/{id}` | 사용자 삭제 |
| GET | `/api/v1/users/search/?q=검색어` | 사용자 이름 검색 |

## 🏛️ 아키텍처 개요

### FE (Frontend) - 미구현
- React, Vue.js, Angular 등의 프론트엔드 프레임워크
- 이 API를 호출하여 사용자 인터페이스 제공
- 실제 프로젝트에서는 `/static` 폴더나 별도 프로젝트로 관리

### BE (Backend) - 현재 구현된 부분
- FastAPI를 사용한 RESTful API
- 레이어드 아키텍처 적용:
  - **Router Layer**: HTTP 요청/응답 처리
  - **Service Layer**: 비즈니스 로직 처리  
  - **Repository Layer**: 데이터 접근 처리
  - **Model Layer**: 데이터 구조 정의

### DB (Database) - 가상으로 구현
- 실제 환경에서는 PostgreSQL, MySQL, MongoDB 등 사용
- 현재는 메모리 기반 가짜 데이터로 동작
- `UserRepository` 클래스에서 실제 DB 연동 로직으로 교체 가능

## 🧪 테스트 구현

### 유닛 테스트
현재 구현된 유닛 테스트는 `UserService` 클래스의 모든 메서드를 대상으로 합니다:

- **create_user**: 사용자 생성 (성공, 이메일 중복 시나리오)
- **get_user_by_id**: 사용자 조회 (성공, 사용자 없음 시나리오)
- **get_all_users**: 전체 사용자 조회
- **update_user**: 사용자 업데이트 (다양한 검증 시나리오)
- **delete_user**: 사용자 삭제 (성공, 실패 시나리오)
- **search_users_by_name**: 이름 검색 (성공, 짧은 검색어 시나리오)

### 테스트 실행
```bash
# 스크립트 사용 (권장)
./scripts.sh test          # 기본 테스트
./scripts.sh test-cov      # 테스트 + 커버리지
./scripts.sh test-html     # 테스트 + HTML 리포트
./scripts.sh coverage      # 커버리지 리포트 보기

# 또는 Make 사용
make test                  # 기본 테스트
make test-cov              # 테스트 + 커버리지
make test-html             # 테스트 + HTML 리포트

# 수동 실행
pytest                                    # 모든 테스트 실행
pytest --cov=services --cov-report=html  # 커버리지와 함께 실행
pytest tests/unit/test_user_service.py   # 특정 테스트 파일 실행
```

### 테스트 커버리지
- 목표: 70% 이상
- 현재 구현: UserService의 모든 메서드와 주요 분기문 테스트
- 커버리지 보고서: `coverage_html/index.html`

### 테스트 특징

- ✅ **Mock 기반**: UserRepository를 Mock으로 대체하여 격리된 테스트
- ✅ **비동기 지원**: pytest-asyncio를 통한 async/await 테스트
- ✅ **Fixture 활용**: 재사용 가능한 테스트 데이터 제공
- ✅ **예외 처리**: HTTPException 발생 시나리오 검증
- ✅ **다양한 시나리오**: 성공, 실패, 엣지 케이스 포함

## 🛠️ 개발 팁

### 1. 테스트 작성 시 고려사항
- Repository는 가짜 데이터를 사용하므로 테스트하기 쉬움
- Service는 Repository를 Mock으로 대체하여 단위 테스트 가능
- 각 레이어별로 독립적인 테스트 작성 가능

### 2. 확장 포인트
- `UserRepository`에 실제 DB 연동 로직 추가
- 인증/권한 미들웨어 추가
- 로깅, 모니터링 기능 추가
- 캐싱 레이어 추가

### 3. 프로덕션 배포 시 고려사항
- 환경별 설정 관리 (개발/스테이징/운영)
- 데이터베이스 마이그레이션
- 보안 설정 (CORS, 인증 등)
- 성능 최적화 (커넥션 풀, 캐싱)

## 📚 주요 기능

- ✅ **Clean Architecture**: 레이어드 아키텍처 패턴 적용
- ✅ **의존성 주입**: 테스트 가능한 코드 구조
- ✅ **Repository Pattern**: 데이터 접근 로직 추상화
- ✅ **Service Layer**: 비즈니스 로직 분리
- ✅ **포괄적 테스트**: pytest를 사용한 유닛 테스트 구현
- ✅ **Mock 테스트**: 격리된 테스트 환경 제공
- ✅ **커버리지 측정**: 70% 이상의 코드 커버리지

## ⚙️ 설정 관리

이 프로젝트는 `pyproject.toml`을 사용하여 도구 설정을 관리합니다:
- **pytest**: 테스트 실행 설정
- **coverage**: 커버리지 측정 설정

## 📖 추가 문서

- [테스트 코드 작성 가이드](tests/docs/unit_test_guide.md)
- [테스트 환경 설정 가이드](tests/docs/test_environment_setup.md)

## 📋 사용 가능한 스크립트 명령어

| 명령어 | 설명 |
|--------|------|
| `install` | 의존성 설치 |
| `run` | FastAPI 서버 실행 (프로덕션) |
| `dev` | FastAPI 개발 서버 실행 (Hot Reload) |
| `test` | 테스트 실행 |
| `test-cov` | 테스트 + 커버리지 측정 |
| `test-html` | 테스트 + HTML 커버리지 리포트 |
| `coverage` | 커버리지 리포트 보기 (브라우저) |
| `clean` | 캐시 및 임시 파일 정리 |

---

**빠른 테스트**: `./scripts.sh test` 또는 `make test` 🧪
