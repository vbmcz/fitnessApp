from dataclasses import dataclass
from datetime import datetime

@dataclass
class CurrentUser:
    id: int
    username: str
    email: str

@dataclass
class Users:
    id: int | None
    username: str | None
    email: str
    password: str
    unit_system: str | None
    created_at: datetime | None
    updated_at: datetime | None

@dataclass
class Measurement:
    id: int | None
    user_id: int
    shoulders: float | None = None
    chest: float | None = None
    biceps: float | None = None
    forearm: float | None = None
    waist: float | None = None
    thigh: float | None = None
    calf: float | None = None
    created_at: datetime | None = None

@dataclass
class Food:
    id: int | None
    name: str
    calories: float
    protein: float = 0.0
    fat: float = 0.0
    carbs: float = 0.0

@dataclass
class Meal:
    id: int | None
    user_id: int
    food_id: int
    amount: float
    eaten_at: datetime | None = None