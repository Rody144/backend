from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from ..config import settings
from ..logging_config import setup_logging, logger
from ..service import UserService
from ..models import CreateUserRequest, CreateUserResponse, User
from ..exceptions import UserAlreadyExists, UserNotFound

setup_logging()
app = FastAPI(title="Aiden API", version="0.1.0")
svc = UserService()

@app.on_event("startup")
async def on_startup():
    logger.info("startup", env=settings.env, debug=settings.debug)

@app.exception_handler(UserAlreadyExists)
async def handle_exists(_: Request, exc: UserAlreadyExists):
    logger.warning("user_exists", email=exc.email)
    return JSONResponse(status_code=409, content={"detail": str(exc)})

@app.exception_handler(UserNotFound)
async def handle_not_found(_: Request, exc: UserNotFound):
    logger.info("user_not_found", user_id=exc.user_id)
    return JSONResponse(status_code=404, content={"detail": str(exc)})

@app.post("/users", response_model=CreateUserResponse, status_code=201)
async def create_user(req: CreateUserRequest):
    res = svc.create_user(req)
    logger.info("user_created", user_id=res.id)
    return res

@app.get("/users/{user_id}", response_model=User)
async def get_user(user_id: int):
    user = svc.get_user(user_id)
    logger.info("user_fetched", user_id=user_id)
    return user