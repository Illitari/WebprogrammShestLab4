from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime

# --- Для создания ---
class PartCreate(BaseModel):
    name: str = Field(..., min_length=2, description="Название запчасти", examples=["Тормозные колодки"])
    part_number: str = Field(..., description="Уникальный артикул запчасти", examples=["BRK-001"])
    price: float = Field(..., gt=0, description="Цена должна быть больше 0", examples=[1500.0])
    description: Optional[str] = Field(None, description="Описание запчасти", examples=["Передние тормозные колодки"])

    class Config:
        json_schema_extra = {
            "example": {
                "name": "Тормозные колодки",
                "part_number": "BRK-001",
                "price": 1500.0,
                "description": "Передние тормозные колодки",
            }
        }

# --- Для обновления (полное) ---
class PartUpdate(BaseModel):
    name: str = Field(..., description="Название запчасти", examples=["Масляный фильтр"])
    part_number: str = Field(..., description="Уникальный артикул запчасти", examples=["FLT-010"])
    price: float = Field(..., gt=0, description="Цена должна быть больше 0", examples=[890.0])
    description: Optional[str] = Field(None, description="Описание запчасти", examples=["Фильтр для двигателя"])

    class Config:
        json_schema_extra = {
            "example": {
                "name": "Масляный фильтр",
                "part_number": "FLT-010",
                "price": 890.0,
                "description": "Фильтр для двигателя",
            }
        }

# --- Для обновления (частичное) ---
class PartPatch(BaseModel):
    name: Optional[str] = Field(None, description="Название запчасти", examples=["Воздушный фильтр"])
    part_number: Optional[str] = Field(None, description="Уникальный артикул запчасти", examples=["AIR-020"])
    price: Optional[float] = Field(None, gt=0, description="Цена должна быть больше 0", examples=[650.0])
    description: Optional[str] = Field(None, description="Описание запчасти", examples=["Фильтр салона"])

    class Config:
        json_schema_extra = {
            "example": {
                "price": 650.0,
                "description": "Фильтр салона",
            }
        }

# --- Ответ (исключая чувствительные данные) ---
class PartResponse(BaseModel):
    id: int = Field(..., description="ID запчасти", examples=[1])
    name: str = Field(..., description="Название запчасти", examples=["Тормозные колодки"])
    part_number: str = Field(..., description="Уникальный артикул запчасти", examples=["BRK-001"])
    price: float = Field(..., description="Цена", examples=[1500.0])
    description: Optional[str] = Field(None, description="Описание запчасти", examples=["Передние тормозные колодки"])
    created_at: Optional[datetime] = Field(None, description="Дата создания записи")

    class Config:
        from_attributes = True
        json_schema_extra = {
            "example": {
                "id": 1,
                "name": "Тормозные колодки",
                "part_number": "BRK-001",
                "price": 1500.0,
                "description": "Передние тормозные колодки",
                "created_at": "2026-05-01T12:00:00",
            }
        }

# --- Пагинация ---
class PaginationMeta(BaseModel):
    total: int = Field(..., description="Общее количество записей", examples=[1])
    page: int = Field(..., description="Текущая страница", examples=[1])
    limit: int = Field(..., description="Размер страницы", examples=[10])
    total_pages: int = Field(..., description="Количество страниц", examples=[1])

class PartsListResponse(BaseModel):
    data: List[PartResponse]
    meta: PaginationMeta

    class Config:
        json_schema_extra = {
            "example": {
                "data": [
                    {
                        "id": 1,
                        "name": "Тормозные колодки",
                        "part_number": "BRK-001",
                        "price": 1500.0,
                        "description": "Передние тормозные колодки",
                        "created_at": "2026-05-01T12:00:00",
                    }
                ],
                "meta": {
                    "total": 1,
                    "page": 1,
                    "limit": 10,
                    "total_pages": 1,
                },
            }
        }
