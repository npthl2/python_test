from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from routers import user_router


# FastAPI 애플리케이션 인스턴스 생성
app = FastAPI(
    title="사용자 관리 API",
    description="""
    파이썬 테스트 코드 교육을 위한 간단한 사용자 관리 API입니다.
    
    ## 기능
    
    * **사용자 생성**: 새로운 사용자를 등록합니다
    * **사용자 조회**: 사용자 정보를 조회합니다
    * **사용자 업데이트**: 사용자 정보를 수정합니다
    * **사용자 삭제**: 사용자를 삭제합니다
    * **사용자 검색**: 이름으로 사용자를 검색합니다
    
    ## 아키텍처
    
    이 API는 다음과 같은 레이어드 아키텍처를 사용합니다:
    - **Controller Layer (Router)**: HTTP 요청/응답 처리
    - **Service Layer**: 비즈니스 로직 처리
    - **Repository Layer**: 데이터 접근 처리
    - **Model Layer**: 데이터 구조 정의
    
    ## 프론트엔드 (FE)
    React, Vue.js, Angular 등의 프론트엔드 프레임워크에서
    이 API를 호출하여 사용자 인터페이스를 구성합니다.
    
    ## 데이터베이스 (DB)
    실제 환경에서는 PostgreSQL, MySQL, MongoDB 등의
    데이터베이스에 사용자 데이터를 저장합니다.
    현재는 교육용으로 메모리에 가짜 데이터를 저장하고 있습니다.
    """,
    version="1.0.0",
    contact={
        "name": "교육팀",
        "email": "education@example.com",
    },
)


# 전역 예외 처리기
@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    """HTTP 예외를 처리하는 글로벌 핸들러"""
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": True,
            "message": exc.detail,
            "status_code": exc.status_code
        }
    )


@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    """일반 예외를 처리하는 글로벌 핸들러"""
    return JSONResponse(
        status_code=500,
        content={
            "error": True,
            "message": "서버 내부 오류가 발생했습니다.",
            "status_code": 500
        }
    )


# 라우터 등록
app.include_router(user_router.router, prefix="/api/v1")


# 루트 엔드포인트
@app.get("/")
async def root():
    """API 정보를 반환하는 루트 엔드포인트"""
    return {
        "message": "사용자 관리 API에 오신 것을 환영합니다!",
        "version": "1.0.0",
        "docs": "/docs",
        "redoc": "/redoc",
        "endpoints": {
            "users": "/api/v1/users",
            "health": "/api/v1/users/health"
        }
    }


# 헬스체크 엔드포인트
@app.get("/health")
async def health_check():
    """전체 애플리케이션의 상태를 확인하는 엔드포인트"""
    return {
        "status": "healthy",
        "application": "user-management-api",
        "version": "1.0.0"
    }


# 애플리케이션 시작 이벤트
@app.on_event("startup")
async def startup_event():
    """애플리케이션 시작 시 실행되는 이벤트 핸들러"""
    print("🚀 사용자 관리 API가 시작되었습니다!")
    print("📚 테스트 코드 교육용 예제 프로젝트")
    print("📖 API 문서: http://localhost:8000/docs")


# 애플리케이션 종료 이벤트
@app.on_event("shutdown")
async def shutdown_event():
    """애플리케이션 종료 시 실행되는 이벤트 핸들러"""
    print("👋 사용자 관리 API가 종료되었습니다!")
    # 실제 환경에서는 여기서 데이터베이스 연결을 정리합니다
    # await database.disconnect()


if __name__ == "__main__":
    import uvicorn
    
    # 개발 환경에서 직접 실행할 때 사용
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,  # 코드 변경 시 자동 재시작
        log_level="info"
    )
