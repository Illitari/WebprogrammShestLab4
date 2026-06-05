import re
from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr, Field, field_validator


PHONE_PATTERN = re.compile(r"^\+?[1-9]\d{10,14}$")


class RegisterRequest(BaseModel):
    email: EmailStr = Field(..., description="Email пользователя", examples=["test@example.com"])
    phone: Optional[str] = Field(None, description="Телефон пользователя", examples=["+79991234567"])
    password: str = Field(..., min_length=8, description="Пароль", examples=["SecurePass123"])

    class Config:
        json_schema_extra = {
            "example": {
                "email": "test@example.com",
                "phone": "+79991234567",
                "password": "SecurePass123",
            }
        }

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, value: Optional[str]) -> Optional[str]:
        if value is None:
            return value
        if not PHONE_PATTERN.match(value):
            raise ValueError("Телефон должен быть в международном формате, например +79991234567")
        return value

    @field_validator("password")
    @classmethod
    def validate_password(cls, value: str) -> str:
        if not re.search(r"[A-Z]", value):
            raise ValueError("Пароль должен содержать хотя бы одну заглавную букву")
        if not re.search(r"[a-z]", value):
            raise ValueError("Пароль должен содержать хотя бы одну строчную букву")
        if not re.search(r"\d", value):
            raise ValueError("Пароль должен содержать хотя бы одну цифру")
        return value


class LoginRequest(BaseModel):
    email: EmailStr = Field(..., description="Email пользователя", examples=["test@example.com"])
    password: str = Field(..., description="Пароль", examples=["SecurePass123"])

    class Config:
        json_schema_extra = {
            "example": {
                "email": "test@example.com",
                "password": "SecurePass123",
            }
        }


class RefreshTokenRequest(BaseModel):
    pass


class ForgotPasswordRequest(BaseModel):
    email: EmailStr = Field(..., description="Email для сброса пароля", examples=["test@example.com"])

    class Config:
        json_schema_extra = {"example": {"email": "test@example.com"}}


class ResetPasswordRequest(BaseModel):
    token: str = Field(..., description="Токен сброса пароля", examples=["reset-token-example"])
    new_password: str = Field(..., min_length=8, description="Новый пароль", examples=["NewSecurePass123"])

    class Config:
        json_schema_extra = {
            "example": {
                "token": "reset-token-example",
                "new_password": "NewSecurePass123",
            }
        }

    @field_validator("new_password")
    @classmethod
    def validate_password(cls, value: str) -> str:
        if not re.search(r"[A-Z]", value):
            raise ValueError("Пароль должен содержать хотя бы одну заглавную букву")
        if not re.search(r"[a-z]", value):
            raise ValueError("Пароль должен содержать хотя бы одну строчную букву")
        if not re.search(r"\d", value):
            raise ValueError("Пароль должен содержать хотя бы одну цифру")
        return value


class UserResponse(BaseModel):
    id: int = Field(..., description="ID пользователя", examples=[1])
    email: str = Field(..., description="Email пользователя", examples=["test@example.com"])
    phone: Optional[str] = Field(None, description="Телефон пользователя", examples=["+79991234567"])
    created_at: Optional[datetime] = Field(None, description="Дата создания пользователя")

    class Config:
        from_attributes = True
        json_schema_extra = {
            "example": {
                "id": 1,
                "email": "test@example.com",
                "phone": "+79991234567",
                "created_at": "2026-05-01T12:00:00",
            }
        }


class WhoamiResponse(BaseModel):
    authenticated: bool = Field(..., description="Признак активной авторизации", examples=[True])
    user: Optional[UserResponse] = None

    class Config:
        json_schema_extra = {
            "example": {
                "authenticated": True,
                "user": {
                    "id": 1,
                    "email": "test@example.com",
                    "phone": "+79991234567",
                    "created_at": "2026-05-01T12:00:00",
                },
            }
        }


class MessageResponse(BaseModel):
    message: str = Field(..., description="Текстовый результат операции", examples=["Операция выполнена успешно"])

    class Config:
        json_schema_extra = {"example": {"message": "Операция выполнена успешно"}}


class AuthUserResponse(BaseModel):
    message: str = Field(..., description="Результат операции", examples=["Успешный вход"])
    user: UserResponse

    class Config:
        json_schema_extra = {
            "example": {
                "message": "Успешный вход",
                "user": {
                    "id": 1,
                    "email": "test@example.com",
                    "phone": "+79991234567",
                    "created_at": "2026-05-01T12:00:00",
                },
            }
        }


class ForgotPasswordResponse(BaseModel):
    message: str = Field(..., description="Результат запроса на сброс пароля")
    reset_token: Optional[str] = Field(
        None,
        description="Учебный токен сброса пароля. В production должен отправляться по email.",
        examples=["reset-token-example"],
    )

    class Config:
        json_schema_extra = {
            "example": {
                "message": "Если пользователь существует, инструкция по сбросу пароля сформирована",
                "reset_token": "reset-token-example",
            }
        }
