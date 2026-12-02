from fastapi import APIRouter, HTTPException, status, Depends, Request
from app.Accounts.schemas import UserCreate, UserOut, UserLogin
from app.Accounts.services import create_user, authenticate_user, email_verification_send, verify_email_token
from app.db.config import SessionDep
from app.Accounts.utils import create_tokens, verify_refresh_token
from fastapi.responses import JSONResponse
from app.Accounts.deps import get_current_user
from app.Accounts.models import User
router = APIRouter()

@router.post("/register",response_model=UserOut)
async def register(session:SessionDep, user: UserCreate):
    return await create_user(session, user)

@router.post("/login")
async def register(session:SessionDep, user_login: UserLogin):
  user =await authenticate_user(session, user_login)
  if not user:
     raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
  
  tokens = await create_tokens(session, user)
  response = JSONResponse(content={
     "message":"Login successful"
  })
  response.set_cookie(
     "acess_token",
     value= tokens["acess_token"],
     httponly=True,
     secure = True,
     samesite="lax",
     max_age=60*60*24*1
  )
  response.set_cookie(
       "refresh_token",
       value= tokens["refresh_token"],
       httponly=True,
       secure = True,
       samesite="lax",
       max_age=60*60*24*7
    )
  return response

@router.get("/me", response_model=UserOut)
async def me(user: User = Depends(get_current_user)):
   return user

@router.post("/refresh")
async def refresh_token(session: SessionDep, request: Request):
   token = request.cookies.get("refresh_token")
   if not token:
      raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing refresh token")

   user = await verify_refresh_token(session, token)
   if not user:
      raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid or expired refresh token")
   tokens = await create_tokens(session, user)
   response = JSONResponse(content={
     "message":"Login successful"
  })
   response.set_cookie(
     "acess_token",
     value= tokens["acess_token"],
     httponly=True,
     secure = True,
     samesite="lax",
     max_age=60*60*24*1
  )
   response.set_cookie(
       "refresh_token",
       value= tokens["refresh_token"],
       httponly=True,
       secure = True,
       samesite="lax",
       max_age=60*60*24*7
    )
   return response

@router.post("/send-verification-email")
async def send_verification_email(user: User = Depends(get_current_user)):
   return await email_verification_send(user)

@router.get("/verify-email")
async def verify_email(session: SessionDep, token:str):
   return await verify_email_token(session,token )
