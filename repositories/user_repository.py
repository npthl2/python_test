from typing import List, Optional
from datetime import datetime
from models.user import User, UserCreate, UserUpdate


class UserRepository:
    """
    사용자 데이터 접근 계층 (Repository Pattern)
    실제 환경에서는 SQLAlchemy, MongoDB 등의 ORM/ODM을 사용하여
    데이터베이스와 상호작용합니다.
    """
    
    def __init__(self):
        # 실제 환경에서는 데이터베이스 연결을 초기화합니다
        # 예: self.db = database_connection
        
        # 교육용으로 메모리에 가짜 데이터를 저장합니다
        self._fake_db: List[dict] = [
            {
                "id": 1,
                "name": "김철수",
                "email": "chulsu@example.com",
                "age": 25,
                "created_at": datetime(2024, 1, 1, 10, 0, 0),
                "updated_at": None
            },
            {
                "id": 2,
                "name": "이영희",
                "email": "younghee@example.com", 
                "age": 30,
                "created_at": datetime(2024, 1, 2, 11, 0, 0),
                "updated_at": None
            }
        ]
        self._next_id = 3

    async def create_user(self, user_data: UserCreate) -> User:
        """
        새 사용자를 생성합니다
        실제 환경에서는 DB에 INSERT 쿼리를 실행합니다
        """
        # 실제 환경: await self.db.execute(INSERT_QUERY, user_data)
        
        new_user_dict = {
            "id": self._next_id,
            "name": user_data.name,
            "email": user_data.email,
            "age": user_data.age,
            "created_at": datetime.now(),
            "updated_at": None
        }
        self._fake_db.append(new_user_dict)
        self._next_id += 1
        
        return User(**new_user_dict)

    async def get_user_by_id(self, user_id: int) -> Optional[User]:
        """
        ID로 사용자를 조회합니다
        실제 환경에서는 DB에서 SELECT 쿼리를 실행합니다
        """
        # 실제 환경: result = await self.db.execute(SELECT_QUERY, user_id)
        
        for user_dict in self._fake_db:
            if user_dict["id"] == user_id:
                return User(**user_dict)
        return None

    async def get_all_users(self) -> List[User]:
        """
        모든 사용자를 조회합니다
        실제 환경에서는 DB에서 SELECT ALL 쿼리를 실행합니다
        """
        # 실제 환경: results = await self.db.execute(SELECT_ALL_QUERY)
        
        return [User(**user_dict) for user_dict in self._fake_db]

    async def update_user(self, user_id: int, update_data: UserUpdate) -> Optional[User]:
        """
        사용자 정보를 업데이트합니다
        실제 환경에서는 DB에서 UPDATE 쿼리를 실행합니다
        """
        # 실제 환경: await self.db.execute(UPDATE_QUERY, user_id, update_data)
        
        for user_dict in self._fake_db:
            if user_dict["id"] == user_id:
                # 변경된 필드만 업데이트
                update_dict = update_data.model_dump(exclude_unset=True)
                if update_dict:
                    user_dict.update(update_dict)
                    user_dict["updated_at"] = datetime.now()
                
                return User(**user_dict)
        return None

    async def delete_user(self, user_id: int) -> bool:
        """
        사용자를 삭제합니다
        실제 환경에서는 DB에서 DELETE 쿼리를 실행합니다
        """
        # 실제 환경: result = await self.db.execute(DELETE_QUERY, user_id)
        
        for i, user_dict in enumerate(self._fake_db):
            if user_dict["id"] == user_id:
                del self._fake_db[i]
                return True
        return False

    async def get_user_by_email(self, email: str) -> Optional[User]:
        """
        이메일로 사용자를 조회합니다
        실제 환경에서는 이메일 인덱스를 사용한 SELECT 쿼리를 실행합니다
        """
        # 실제 환경: result = await self.db.execute(SELECT_BY_EMAIL_QUERY, email)
        
        for user_dict in self._fake_db:
            if user_dict["email"] == email:
                return User(**user_dict)
        return None
