from sqlalchemy import insert

from app.dao.base import BaseDAO
from app.users.models import Users
from app.database import  async_session_maker


class UserDAO(BaseDAO):
    model = Users

    @classmethod
    async def register_user(cls, **data):
        async with async_session_maker() as session:
            query = insert(cls.model).values(**data)
            await session.execute(query)
            await session.commit()
