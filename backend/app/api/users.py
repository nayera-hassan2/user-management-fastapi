from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.schemas.user import UserCreate, UserUpdate, UserResponse, UserOut
from app.crud import user as crud_user
from app.utils.logger import logger


router = APIRouter(prefix="/users", tags=["Users"])


# CREATE USER
@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(
    user: UserCreate,
    db: AsyncSession = Depends(get_db)
):
    logger.info(f"Creating user with email: {user.email}")

    created = await crud_user.create_user(db, user)
    if not created:

        logger.warning("User creation failed - duplicate email")
       
        raise HTTPException(
            status_code=409,
            detail="User with this email already exists"
        )
        logger.info(f"[CREATE SUCCESS] User created with ID: {created.id}")
    return created

# GET USERS
@router.get("/", response_model=list[UserOut])
async def read_users(db: AsyncSession = Depends(get_db)):
    logger.info("[FETCH] Fetching all active users")

    users = await crud_user.get_users(db)

    logger.info(f"[FETCH SUCCESS] {len(users)} users returned")
    return users


# UPDATE USER
@router.put("/{user_id}", response_model=UserResponse)
async def update_user(
    user_id: int,
    user: UserUpdate,
    db: AsyncSession = Depends(get_db)
):
    logger.info(f"[UPDATE] Attempting update for user ID: {user_id}")

    updated = await crud_user.update_user(db, user_id, user)

    if not updated:
        logger.warning(f"[UPDATE FAILED] User not found: ID {user_id}")
        raise HTTPException(status_code=404, detail="User not found")

    logger.info(f"[UPDATE SUCCESS] User updated: ID {user_id}")
    return updated


# HARD DELETE USER
@router.delete("/{user_id}")
async def delete_user(
    user_id: int,
    db: AsyncSession = Depends(get_db)
):
    logger.info(f"[DELETE] Attempting soft delete for user ID: {user_id}")

    deleted = await crud_user.soft_delete_user(db, user_id)
    if not deleted:

        logger.warning(f"[DELETE FAILED] User not found: ID {user_id}")

        raise HTTPException(status_code=404, detail="User not found")
    
    logger.info(f"[DELETE SUCCESS] User soft deleted: ID {user_id}")
    
    return {"message": "User deleted successfully"}
