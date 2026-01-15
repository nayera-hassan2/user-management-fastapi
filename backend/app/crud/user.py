from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.exc import IntegrityError
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate


# CREATE USER
async def create_user(db: AsyncSession, user: UserCreate):
    new_user = User(**user.model_dump())
    db.add(new_user)

    try:
        await db.commit()
        await db.refresh(new_user)
        return new_user
    except IntegrityError:
        await db.rollback()
        return None


# GET USERS (ONLY NOT DELETED)
async def get_users(db: AsyncSession):
    result = await db.execute(
        select(User).where(User.is_deleted == False)
    )
    return result.scalars().all()


# UPDATE USER (ONLY IF NOT DELETED)
async def update_user(db: AsyncSession, user_id: int, user: UserUpdate):
    result = await db.execute(
        select(User).where(
            User.id == user_id,
            User.is_deleted == False
        )
    )
    db_user = result.scalar_one_or_none()

    if not db_user:
        return None

    for key, value in user.model_dump(exclude_unset=True).items():
        setattr(db_user, key, value)

    await db.commit()
    await db.refresh(db_user)
    return db_user


# SOFT DELETE USER
async def soft_delete_user(db: AsyncSession, user_id: int):
    result = await db.execute(
        select(User).where(
            User.id == user_id,
            User.is_deleted == False
        )
    )
    db_user = result.scalar_one_or_none()

    if not db_user:
        return None

    db_user.is_deleted = True
    db_user.is_active = False
    await db.commit()

    return db_user
