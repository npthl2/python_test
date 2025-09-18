@echo off
:: FastAPI 사용자 관리 API - Windows 실행 스크립트
:: 사용법: scripts.bat [command]

if "%1"=="" goto help
if "%1"=="help" goto help
if "%1"=="install" goto install
if "%1"=="run" goto run
if "%1"=="dev" goto dev
if "%1"=="test" goto test
if "%1"=="test-cov" goto test_cov
if "%1"=="test-html" goto test_html
if "%1"=="coverage" goto coverage
if "%1"=="clean" goto clean
goto help

:help
echo FastAPI 사용자 관리 API - Windows 실행 스크립트
echo.
echo 사용법: scripts.bat [command]
echo.
echo 명령어:
echo   install     의존성 설치
echo   run         FastAPI 서버 실행 (프로덕션)
echo   dev         FastAPI 개발 서버 실행 (hot reload)
echo   test        테스트 실행
echo   test-cov    테스트 + 커버리지 측정
echo   test-html   테스트 + HTML 커버리지 리포트
echo   coverage    커버리지 리포트 보기 (브라우저)
echo   clean       캐시 및 임시 파일 정리
echo   help        이 도움말 표시
echo.
goto end

:install
echo 📦 의존성을 설치하는 중...
pip install -r requirements.txt
if errorlevel 1 (
    echo ❌ 의존성 설치 실패!
    goto end
)
echo ✅ 의존성 설치 완료!
goto end

:run
echo 🚀 FastAPI 서버를 시작합니다...
echo 💡 서버 주소: http://localhost:8000
echo 📖 API 문서: http://localhost:8000/docs
python main.py
goto end

:dev
echo 🔥 개발 서버를 시작합니다 (Hot Reload)...
echo 💡 서버 주소: http://localhost:8000
echo 📖 API 문서: http://localhost:8000/docs
uvicorn main:app --reload --host 0.0.0.0 --port 8000
goto end

:test
echo 🧪 테스트를 실행합니다...
python -m pytest
if errorlevel 1 (
    echo ❌ 테스트 실패!
    goto end
)
echo ✅ 테스트 완료!
goto end

:test_cov
echo 🧪 테스트 + 커버리지를 실행합니다...
python -m pytest --cov=services --cov-report=term-missing
if errorlevel 1 (
    echo ❌ 테스트 실패!
    goto end
)
echo ✅ 테스트 및 커버리지 측정 완료!
goto end

:test_html
echo 🧪 테스트 + HTML 커버리지 리포트를 생성합니다...
python -m pytest --cov=services --cov-report=html --cov-report=term-missing
if errorlevel 1 (
    echo ❌ 테스트 실패!
    goto end
)
echo ✅ 테스트 완료! HTML 리포트가 htmlcov\ 폴더에 생성되었습니다.
goto end

:coverage
if not exist "htmlcov\index.html" (
    echo ❌ HTML 커버리지 리포트가 없습니다.
    echo 먼저 'scripts.bat test-html' 명령을 실행해주세요.
    goto end
)
echo 🌐 커버리지 리포트를 브라우저에서 엽니다...
start htmlcov\index.html
goto end

:clean
echo 🧹 캐시 및 임시 파일을 정리합니다...
for /d /r %%i in (__pycache__) do @if exist "%%i" rd /s /q "%%i" 2>nul
for /r %%i in (*.pyc) do @if exist "%%i" del /q "%%i" 2>nul
if exist ".pytest_cache" rd /s /q ".pytest_cache" 2>nul
for %%i in (.coverage*) do @if exist "%%i" del /q "%%i" 2>nul
echo ✅ 정리 완료!
goto end

:end
