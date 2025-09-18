# 테스트 환경 설정 가이드

이 문서는 Python pytest 테스트 환경을 설정하는 방법에 대한 단계별 가이드입니다.

## 📦 필수 패키지 설치

### 1. 기본 설치
```bash
# 기본 의존성 설치
pip install -r requirements.txt

# 또는 개별 설치
pip install pytest==7.4.3
pip install pytest-asyncio==0.21.1
pip install pytest-cov==4.1.0
pip install pytest-mock==3.12.0
```

### 2. 가상환경 설정 (권장)
```bash
# 가상환경 생성
python -m venv test_env

# 가상환경 활성화
# Windows
test_env\Scripts\activate
# macOS/Linux  
source test_env/bin/activate

# 의존성 설치
pip install -r requirements.txt
```

## ⚙️ pytest 설정

### 1. pyproject.toml 파일 구성
프로젝트 루트에 `pyproject.toml` 파일이 이미 구성되어 있습니다:

```toml
[tool.pytest.ini_options]
testpaths = ["tests"]                # 테스트 파일 위치
python_files = ["test_*.py", "*_test.py"]   # 테스트 파일 패턴
python_classes = ["Test*"]           # 테스트 클래스 패턴
python_functions = ["test_*"]        # 테스트 함수 패턴
addopts = [
    "--verbose",                     # 상세 출력
    "--tb=short",                    # 간단한 트레이스백
    "--cov=services",                # 커버리지 대상
    "--cov-report=html:htmlcov",     # HTML 리포트
    "--cov-report=term-missing",     # 터미널 리포트
    "--cov-fail-under=70",          # 최소 커버리지 70%
    "--asyncio-mode=auto",          # 비동기 모드 자동
]
markers = [
    "unit: Unit tests",
    "slow: Slow tests", 
    "integration: Integration tests",
]
filterwarnings = [
    "ignore::DeprecationWarning",
    "ignore::PendingDeprecationWarning",
]

[tool.coverage.run]
source = ["services"]
```

`pyproject.toml`은 Python 프로젝트의 표준 설정 파일로, 현재는 pytest와 기본적인 coverage 설정만 포함되어 있으며, 필요에 따라 다른 개발 도구들의 설정을 추가할 수 있습니다.

### 2. conftest.py 파일
`tests/conftest.py`에는 공통 fixture들이 정의되어 있습니다:
- `mock_user_repository`: UserRepository Mock 객체
- `user_service`: UserService 인스턴스
- `sample_user`: 테스트용 User 데이터
- `sample_user_create`: 테스트용 UserCreate 데이터
- `sample_user_update`: 테스트용 UserUpdate 데이터
- `sample_users`: 테스트용 User 리스트

## 🚀 테스트 실행 방법

### 1. 기본 실행
```bash
# 모든 테스트 실행
pytest

# 특정 디렉토리 테스트
pytest tests/unit/

# 특정 파일 테스트
pytest tests/unit/test_user_service.py

# 특정 테스트 클래스 실행
pytest tests/unit/test_user_service.py::TestUserService

# 특정 테스트 메서드 실행
pytest tests/unit/test_user_service.py::TestUserService::test_create_user_success
```

### 2. 커버리지와 함께 실행
```bash
# 커버리지 측정과 함께 실행
pytest --cov=services

# HTML 리포트 생성
pytest --cov=services --cov-report=html

# 특정 커버리지 이상 요구
pytest --cov=services --cov-fail-under=80
```

### 3. 다양한 실행 옵션
```bash
# 상세 출력
pytest -v

# 매우 상세한 출력
pytest -vvv

# 첫 실패에서 중단
pytest -x

# 최대 N개까지 실패 허용
pytest --maxfail=3

# print 출력 표시
pytest -s

# 패턴으로 테스트 선택
pytest -k "create_user"

# 마커로 테스트 선택
pytest -m "unit"

# 병렬 실행 (pytest-xdist 설치 필요)
pip install pytest-xdist
pytest -n auto  # CPU 코어 수만큼 병렬 실행
```

## 📊 커버리지 분석

### 1. 커버리지 보고서 확인
```bash
# 터미널에서 커버리지 확인
pytest --cov=services --cov-report=term-missing

# HTML 보고서 생성 후 확인
pytest --cov=services --cov-report=html
# 생성된 coverage_html/index.html 파일을 브라우저로 열기
```

### 2. 커버리지 분석 방법
- **Line Coverage**: 실행된 코드 라인 비율
- **Branch Coverage**: 실행된 분기문 비율  
- **Function Coverage**: 호출된 함수 비율

### 3. 커버리지 개선
```bash
# 누락된 라인 확인
pytest --cov=services --cov-report=term-missing

# 특정 파일의 상세 커버리지
pytest --cov=services.user_service --cov-report=term-missing
```

## 🔧 IDE 통합 설정

### 1. Visual Studio Code
`.vscode/settings.json` 파일 생성:
```json
{
    "python.testing.pytestEnabled": true,
    "python.testing.pytestArgs": [
        "tests"
    ],
    "python.testing.cwd": "${workspaceFolder}",
    "python.testing.autoTestDiscoverOnSaveEnabled": true
}
```

### 2. PyCharm
1. File → Settings → Tools → Python Integrated Tools
2. Default test runner: pytest 선택
3. Test runner options에 추가 옵션 입력

### 3. VS Code Extensions (권장)
- Python Test Explorer
- Coverage Gutters
- Python Docstring Generator

## 🐛 디버깅 설정

### 1. 테스트 디버깅
```python
# 테스트에서 breakpoint 사용
def test_example():
    breakpoint()  # 디버거 중단점
    assert True

# 또는 pdb 사용
import pdb
def test_example():
    pdb.set_trace()  # 디버거 시작
    assert True
```

### 2. 로그 설정
`conftest.py`에 로깅 설정 추가:
```python
import logging
import pytest

@pytest.fixture(autouse=True)
def configure_logging():
    logging.basicConfig(
        level=logging.DEBUG,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
```

### 3. 비동기 디버깅
```python
import asyncio
import logging

# 비동기 로깅 활성화
logging.getLogger('asyncio').setLevel(logging.DEBUG)
```

## 🚨 문제 해결

### 1. 일반적인 오류와 해결

#### ImportError
```bash
# 오류: ModuleNotFoundError: No module named 'services'
# 해결: PYTHONPATH 설정
export PYTHONPATH="${PYTHONPATH}:${PWD}"

# Windows
set PYTHONPATH=%PYTHONPATH%;%cd%

# 또는 pytest 실행 시
python -m pytest
```

#### 비동기 테스트 오류
```bash
# 오류: RuntimeError: There is no current event loop in thread
# 해결: pytest-asyncio 설치 및 설정 확인
pip install pytest-asyncio

# pytest.ini에 추가
[tool:pytest]
asyncio_mode = auto
```

#### 커버리지 측정 안됨
```bash
# coverage 패키지가 설치되었는지 확인
pip install coverage pytest-cov

# 커버리지 대상 경로 확인
pytest --cov=. --cov-report=term-missing
```

### 2. 성능 최적화

#### 테스트 실행 속도 개선
```bash
# 병렬 실행
pip install pytest-xdist
pytest -n auto

# 캐시 사용
pytest --cache-clear  # 캐시 초기화
pytest                # 두 번째부터는 캐시 활용

# 특정 테스트만 실행
pytest -k "not slow"  # slow 마커 제외
```

#### 메모리 사용량 최적화
```python
# conftest.py에 메모리 정리
@pytest.fixture(autouse=True)
def cleanup():
    yield
    # 테스트 후 정리 작업
    gc.collect()
```

## 📋 환경 검증 체크리스트

설정이 완료되었다면 다음을 확인하세요:

### 기본 설정 확인
```bash
# Python 버전 확인 (3.8 이상 권장)
python --version

# pytest 설치 확인
pytest --version

# 의존성 설치 확인
pip list | grep pytest
```

### 테스트 실행 확인
```bash
# 기본 테스트 실행
pytest tests/unit/test_user_service.py -v

# 커버리지 측정 확인
pytest --cov=services --cov-report=term

# HTML 리포트 생성 확인
pytest --cov=services --cov-report=html
ls -la coverage_html/
```

### 최종 검증
- [ ] pytest 명령어가 정상 실행됨
- [ ] 모든 테스트가 통과함
- [ ] 커버리지가 70% 이상임
- [ ] HTML 리포트가 정상 생성됨
- [ ] IDE에서 테스트 탐지됨
- [ ] 비동기 테스트가 정상 동작함

## 🔄 지속적인 테스트 실행

### 1. 파일 변경 감지
```bash
# pytest-watch 설치
pip install pytest-watch

# 파일 변경 시 자동 테스트 실행
ptw tests/
```

### 2. pre-commit 훅 설정
`.pre-commit-config.yaml` 생성:
```yaml
repos:
  - repo: local
    hooks:
      - id: pytest
        name: pytest
        entry: pytest
        language: system
        pass_filenames: false
        always_run: true
```

### 3. GitHub Actions (CI/CD)
`.github/workflows/test.yml`:
```yaml
name: Test
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-python@v2
        with:
          python-version: '3.8'
      - run: pip install -r requirements.txt
      - run: pytest --cov=services --cov-fail-under=70
```

이제 테스트 환경이 완전히 설정되었습니다!
