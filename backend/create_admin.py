
import asyncio
from .database import engine, AsyncSessionLocal
from .models import User
from .auth import get_password_hash
from sqlalchemy import select

async def create_admin():
    async with AsyncSessionLocal() as session:
        q = await session.execute(select(User).where(User.username == 'admin'))
        if q.scalars().first():
            print("Admin already exists")
            return
        admin = User(username='admin', full_name='Administrator', hashed_password=get_password_hash('admin123'), role='Admin')
        session.add(admin)
        await session.commit()
        print("Admin created with username 'admin' and password 'admin123' (change after first login)")

if __name__ == '__main__':
    asyncio.run(create_admin())
