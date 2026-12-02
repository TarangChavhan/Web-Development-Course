from fastapi import HTTPException, status, Request
from sqlalchemy import select
from app.db.config import SessionDep
from app.Accounts.models import User
from app.Accounts.utils import decode_token

async def get_current_user(session: SessionDep, request: Request):
    token = request.cookies.get("acess_token")

    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing Access Token",
            headers={"WWW-Authenticate":"Bearer"}
        )
    payload = decode_token(token)
    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Inavlid or expired token",
            headers={"WWW-Authenticate":"Bearer"}
        )

    user_id = payload.get("sub")
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Inavlid token",
            headers={"WWW-Authenticate":"Bearer"}
        )
    stmt = select(User).where(User.id==int(user_id))
    result = await session.scalars(stmt)
    user = result.first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found",
            headers={"WWW-Authenticate":"Bearer"}
        )
    return user