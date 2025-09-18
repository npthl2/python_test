# FastAPI 사용자 관리 API - Makefile
# 사용법: make [target]

.PHONY: help install run dev test test-cov test-html coverage clean

# 기본 타겟
help: ## 도움말 표시
	@echo "FastAPI 사용자 관리 API - Make 명령어"
	@echo ""
	@echo "사용법: make [target]"
	@echo ""
	@echo "타겟:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-12s\033[0m %s\n", $$1, $$2}'
	@echo ""

install: ## 의존성 설치
	@echo "📦 의존성을 설치하는 중..."
	pip install -r requirements.txt
	@echo "✅ 의존성 설치 완료!"

run: ## FastAPI 서버 실행 (프로덕션)
	@echo "🚀 FastAPI 서버를 시작합니다..."
	@echo "💡 서버 주소: http://localhost:8000"
	@echo "📖 API 문서: http://localhost:8000/docs"
	python main.py

dev: ## FastAPI 개발 서버 실행 (hot reload)
	@echo "🔥 개발 서버를 시작합니다 (Hot Reload)..."
	@echo "💡 서버 주소: http://localhost:8000"
	@echo "📖 API 문서: http://localhost:8000/docs"
	uvicorn main:app --reload --host 0.0.0.0 --port 8000

test: ## 테스트 실행
	@echo "🧪 테스트를 실행합니다..."
	python -m pytest
	@echo "✅ 테스트 완료!"

test-cov: ## 테스트 + 커버리지 측정
	@echo "🧪 테스트 + 커버리지를 실행합니다..."
	python -m pytest --cov=services --cov-report=term-missing
	@echo "✅ 테스트 및 커버리지 측정 완료!"

test-html: ## 테스트 + HTML 커버리지 리포트
	@echo "🧪 테스트 + HTML 커버리지 리포트를 생성합니다..."
	python -m pytest --cov=services --cov-report=html --cov-report=term-missing
	@echo "✅ 테스트 완료! HTML 리포트가 htmlcov/ 폴더에 생성되었습니다."

coverage: ## 커버리지 리포트 보기 (브라우저)
	@if [ ! -f "htmlcov/index.html" ]; then \
		echo "❌ HTML 커버리지 리포트가 없습니다."; \
		echo "먼저 'make test-html' 명령을 실행해주세요."; \
		exit 1; \
	fi
	@echo "🌐 커버리지 리포트를 브라우저에서 엽니다..."
	@if command -v open >/dev/null 2>&1; then \
		open htmlcov/index.html; \
	elif command -v xdg-open >/dev/null 2>&1; then \
		xdg-open htmlcov/index.html; \
	else \
		echo "브라우저를 자동으로 열 수 없습니다."; \
		echo "수동으로 htmlcov/index.html 파일을 브라우저에서 열어주세요."; \
	fi

clean: ## 캐시 및 임시 파일 정리
	@echo "🧹 캐시 및 임시 파일을 정리합니다..."
	@find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	@find . -name "*.pyc" -delete 2>/dev/null || true
	@rm -rf .pytest_cache 2>/dev/null || true
	@rm -f .coverage* 2>/dev/null || true
	@echo "✅ 정리 완료!"
