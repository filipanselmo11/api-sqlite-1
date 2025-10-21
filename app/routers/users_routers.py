from fastapi import APIRouter, Depends, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from database import get_db
from repositories.user_repository import UserRepository
from services.user_service import UserService
# from schemas.user_schema import UserCreate, UserResponse

router = APIRouter(prefix="/users", tags=["Users"])
templates = Jinja2Templates(directory="templates")

@router.get("/", response_class=HTMLResponse)
def get_users(request: Request, db: Session = Depends(get_db)):
    service = UserService(UserRepository(db))
    users = service.get_users()
    return templates.TemplateResponse("index.html", {"request":request, "users": users})


@router.get("/create", response_class=HTMLResponse)
def create_user_form(request: Request):
    return templates.TemplateResponse("create_user.html", {"request": request})

@router.post("/create")
def create_user(
    db: Session = Depends(get_db),
    name: str = Form(...),
    email: str = Form(...),
):
    service = UserService(UserRepository(db))
    service.create_user(user_data={"name": name, "email": email})
    return RedirectResponse(url="/users", status_code=303)

@router.get("/{user_id}", response_class=HTMLResponse)
def detail_user(user_id: int, request: Request, db: Session = Depends(get_db)):
    service = UserService(UserRepository(db))
    user = service.get_user_by_id(user_id)
    return templates.TemplateResponse("detail_user.html", {"request": request, "user": user})