from pydantic import BaseModel, Field, validator, computed_field
from typing import List, Optional
from enum import Enum
from decimal import Decimal
import re


class FoodCategory(str, Enum):
    APPETIZER = "appetizer"
    MAIN_COURSE = "main_course"
    DESSERT = "dessert"
    BEVERAGE = "beverage"
    SIDE_DISH = "side_dish"
    SALAD = "salad"


class FoodItem(BaseModel):
    class Config:
        json_encoders = {
            Decimal: lambda v: str(v)
        }
    
        id: Optional[int] = None
        name: str = Field(..., min_length=3, max_length=100)
        description: str = Field(..., min_length=10, max_length=500)
        category: FoodCategory
        price: Decimal
        is_available: bool = True
        preparation_time: int = Field(..., ge=1, le=120)
        ingredients: List[str]
        calories: Optional[int] = Field(None, gt=0)
        is_vegetarian: bool = False
        is_spicy: bool = False

    @validator('name')
    def validate_name(cls, v):
        if not re.match(r'^[a-zA-Z\s]+$', v):
            raise ValueError('Name should only contain letters and spaces')
        return v

    @validator('price')
    def validate_price(cls, v):
        if v < 1 or v > 100:
            raise ValueError('Price must be between $1.00 and $100.00')
        return v

    @validator('is_spicy')
    def validate_spicy_for_category(cls, v, values):
        if 'category' in values:
            if values['category'] in [FoodCategory.DESSERT, FoodCategory.BEVERAGE] and v:
                raise ValueError('Desserts and beverages cannot be marked as spicy')
        return v

    @validator('ingredients')
    def validate_ingredients(cls, v):
        if not v or len(v) == 0:
            raise ValueError('At least one ingredient is required')
        return v

    @validator('calories')
    def validate_calories_for_vegetarian(cls, v, values):
        if v and 'is_vegetarian' in values and values['is_vegetarian'] and v >= 800:
            raise ValueError('Vegetarian items should have calories < 800')
        return v

    @validator('preparation_time')
    def validate_preparation_time_for_beverages(cls, v, values):
        if 'category' in values and values['category'] == FoodCategory.BEVERAGE and v > 10:
            raise ValueError('Preparation time for beverages should be ≤ 10 minutes')
        return v

    @validator('price', always=True)
    def compute_price_category(cls, v, values):
        if v is not None:
            if v < 10:
                values['price_category'] = "Budget"
            elif v <= 25:
                values['price_category'] = "Mid-range"
            else:
                values['price_category'] = "Premium"
        return v

    @validator('is_vegetarian', 'is_spicy', always=True)
    def compute_dietary_info(cls, v, values):
        info = []
        if values.get('is_vegetarian'):
            info.append("Vegetarian")
        if values.get('is_spicy'):
            info.append("Spicy")
        values['dietary_info'] = info
        return v

    @property
    def price_category(self) -> str:
        if self.price < 10:
            return "Budget"
        elif self.price <= 25:
            return "Mid-range"
        else:
            return "Premium"

    @property
    def dietary_info(self) -> List[str]:
        info = []
        if self.is_vegetarian:
            info.append("Vegetarian")
        if self.is_spicy:
            info.append("Spicy")
        return info

    def model_dump(self, *args, **kwargs):
        d = super().model_dump(*args, **kwargs)
        d['price_category'] = self.price_category
        d['dietary_info'] = self.dietary_info
        return d


class FoodItemCreate(BaseModel):
    name: str = Field(..., min_length=3, max_length=100)
    description: str = Field(..., min_length=10, max_length=500)
    category: FoodCategory
    price: Decimal
    is_available: bool = True
    preparation_time: int = Field(..., ge=1, le=120)
    ingredients: List[str]
    calories: Optional[int] = Field(None, gt=0)
    is_vegetarian: bool = False
    is_spicy: bool = False

    @validator('name')
    def validate_name(cls, v):
        if not re.match(r'^[a-zA-Z\s]+$', v):
            raise ValueError('Name should only contain letters and spaces')
        return v

    @validator('price')
    def validate_price(cls, v):
        if v < 1 or v > 100:
            raise ValueError('Price must be between $1.00 and $100.00')
        return v

    @validator('is_spicy')
    def validate_spicy_for_category(cls, v, values):
        if 'category' in values:
            if values['category'] in [FoodCategory.DESSERT, FoodCategory.BEVERAGE] and v:
                raise ValueError('Desserts and beverages cannot be marked as spicy')
        return v

    @validator('ingredients')
    def validate_ingredients(cls, v):
        if not v or len(v) == 0:
            raise ValueError('At least one ingredient is required')
        return v

    @validator('calories')
    def validate_calories_for_vegetarian(cls, v, values):
        if v and 'is_vegetarian' in values and values['is_vegetarian'] and v >= 800:
            raise ValueError('Vegetarian items should have calories < 800')
        return v

    @validator('preparation_time')
    def validate_preparation_time_for_beverages(cls, v, values):
        if 'category' in values and values['category'] == FoodCategory.BEVERAGE and v > 10:
            raise ValueError('Preparation time for beverages should be ≤ 10 minutes')
        return v


class FoodItemUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=3, max_length=100)
    description: Optional[str] = Field(None, min_length=10, max_length=500)
    category: Optional[FoodCategory] = None
    price: Optional[Decimal] = None
    is_available: Optional[bool] = None
    preparation_time: Optional[int] = Field(None, ge=1, le=120)
    ingredients: Optional[List[str]] = None
    calories: Optional[int] = Field(None, gt=0)
    is_vegetarian: Optional[bool] = None
    is_spicy: Optional[bool] = None

    @validator('name')
    def validate_name(cls, v):
        if v is not None and not re.match(r'^[a-zA-Z\s]+$', v):
            raise ValueError('Name should only contain letters and spaces')
        return v

    @validator('price')
    def validate_price(cls, v):
        if v is not None and (v < 1 or v > 100):
            raise ValueError('Price must be between $1.00 and $100.00')
        return v 