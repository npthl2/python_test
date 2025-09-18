#!/bin/bash

# FastAPI 사용자 관리 API - 실행 스크립트
# 사용법: ./scripts.sh [command]

set -e  # 에러 발생시 스크립트 중단

# 색상 정의
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

print_help() {
    echo -e "${BLUE}FastAPI 사용자 관리 API - 실행 스크립트${NC}"
    echo ""
    echo "사용법: ./scripts.sh [command]"
    echo ""
    echo "명령어:"
    echo -e "  ${GREEN}install${NC}     의존성 설치"
    echo -e "  ${GREEN}run${NC}         FastAPI 서버 실행 (프로덕션)"
    echo -e "  ${GREEN}dev${NC}         FastAPI 개발 서버 실행 (hot reload)"
    echo -e "  ${GREEN}test${NC}        테스트 실행"
    echo -e "  ${GREEN}test-cov${NC}    테스트 + 커버리지 측정"
    echo -e "  ${GREEN}test-html${NC}   테스트 + HTML 커버리지 리포트"
    echo -e "  ${GREEN}coverage${NC}    커버리지 리포트 보기 (브라우저)"
    echo -e "  ${GREEN}clean${NC}       캐시 및 임시 파일 정리"
    echo -e "  ${GREEN}help${NC}        이 도움말 표시"
    echo ""
}

install_deps() {
    echo -e "${YELLOW}📦 의존성을 설치하는 중...${NC}"
    pip install -r requirements.txt
    echo -e "${GREEN}✅ 의존성 설치 완료!${NC}"
}

run_server() {
    echo -e "${YELLOW}🚀 FastAPI 서버를 시작합니다...${NC}"
    echo -e "${BLUE}💡 서버 주소: http://localhost:8000${NC}"
    echo -e "${BLUE}📖 API 문서: http://localhost:8000/docs${NC}"
    python main.py
}

run_dev_server() {
    echo -e "${YELLOW}🔥 개발 서버를 시작합니다 (Hot Reload)...${NC}"
    echo -e "${BLUE}💡 서버 주소: http://localhost:8000${NC}"
    echo -e "${BLUE}📖 API 문서: http://localhost:8000/docs${NC}"
    uvicorn main:app --reload --host 0.0.0.0 --port 8000
}

run_tests() {
    echo -e "${YELLOW}🧪 테스트를 실행합니다...${NC}"
    python -m pytest
    echo -e "${GREEN}✅ 테스트 완료!${NC}"
}

run_tests_with_coverage() {
    echo -e "${YELLOW}🧪 테스트 + 커버리지를 실행합니다...${NC}"
    python -m pytest --cov=services --cov-report=term-missing
    echo -e "${GREEN}✅ 테스트 및 커버리지 측정 완료!${NC}"
}

run_tests_with_html() {
    echo -e "${YELLOW}🧪 테스트 + HTML 커버리지 리포트를 생성합니다...${NC}"
    python -m pytest --cov=services --cov-report=html --cov-report=term-missing
    echo -e "${GREEN}✅ 테스트 완료! HTML 리포트가 htmlcov/ 폴더에 생성되었습니다.${NC}"
}

open_coverage() {
    if [ ! -f "htmlcov/index.html" ]; then
        echo -e "${RED}❌ HTML 커버리지 리포트가 없습니다.${NC}"
        echo -e "${YELLOW}먼저 'test-html' 명령을 실행해주세요.${NC}"
        exit 1
    fi
    
    echo -e "${BLUE}🌐 커버리지 리포트를 브라우저에서 엽니다...${NC}"
    # macOS
    if command -v open &> /dev/null; then
        open htmlcov/index.html
    # Linux
    elif command -v xdg-open &> /dev/null; then
        xdg-open htmlcov/index.html
    else
        echo -e "${YELLOW}브라우저를 자동으로 열 수 없습니다.${NC}"
        echo -e "${BLUE}수동으로 htmlcov/index.html 파일을 브라우저에서 열어주세요.${NC}"
    fi
}

clean_cache() {
    echo -e "${YELLOW}🧹 캐시 및 임시 파일을 정리합니다...${NC}"
    
    # Python 캐시 삭제
    find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
    find . -name "*.pyc" -delete 2>/dev/null || true
    
    # pytest 캐시 삭제
    rm -rf .pytest_cache 2>/dev/null || true
    
    # coverage 파일 삭제
    rm -f .coverage* 2>/dev/null || true
    
    echo -e "${GREEN}✅ 정리 완료!${NC}"
}

# 메인 로직
case "${1:-help}" in
    "install")
        install_deps
        ;;
    "run")
        run_server
        ;;
    "dev")
        run_dev_server
        ;;
    "test")
        run_tests
        ;;
    "test-cov")
        run_tests_with_coverage
        ;;
    "test-html")
        run_tests_with_html
        ;;
    "coverage")
        open_coverage
        ;;
    "clean")
        clean_cache
        ;;
    "help"|*)
        print_help
        ;;
esac
