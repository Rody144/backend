import pytest
from aiden.service import UserService
from aiden.models import CreateUserRequest
from aiden.exceptions import UserAlreadyExists, UserNotFound

def test_create_user_and_get():
    svc = UserService()
    svc.reset()  # Ensure clean state if UserService retains state
    res = svc.create_user(CreateUserRequest(name="Jen", email="jen@example.com"))
    assert res.id == 1
    user = svc.get_user(1)
    assert user.email == "jen@example.com"

def test_create_user_duplicate_email():
    svc = UserService()
    svc.reset()  # Ensure clean state if UserService retains state
    svc.create_user(CreateUserRequest(name="A", email="dupe@example.com"))
    with pytest.raises(UserAlreadyExists):
        svc.create_user(CreateUserRequest(name="B", email="dupe@example.com"))

def test_get_user_not_found():
    svc = UserService()
    svc.reset()  # Ensure clean state if UserService retains state
    with pytest.raises(UserNotFound):
        svc.get_user(99)