from fastapi import FastAPI, HTTPException, status
from typing import List
import uvicorn

from models import FoodItem, FoodItemCreate, FoodItemUpdate, FoodCategory
from database import (
    get_all_menu_items,
    get_menu_item_by_id,
    create_menu_item,
    update_menu_item,
    delete_menu_item,
    get_menu_items_by_category,
    initialize_sample_data
)

app = FastAPI(
    title="Food Menu Management API",
    description="A simple API for managing restaurant menu items",
    version="1.0.0"
)

# Initialize sample data on startup
@app.on_event("startup")
async def startup_event():
    initialize_sample_data()


@app.get("/", tags=["Root"])
async def root():
    """Root endpoint with API information."""
    return {
        "message": "Welcome to Food Menu Management API",
        "version": "1.0.0",
        "docs": "/docs",
        "endpoints": {
            "GET /menu": "Get all menu items",
            "GET /menu/{item_id}": "Get specific menu item",
            "POST /menu": "Add new menu item (staff only)",
            "PUT /menu/{item_id}": "Update existing menu item",
            "DELETE /menu/{item_id}": "Remove menu item from menu",
            "GET /menu/category/{category}": "Get items by category"
        }
    }


@app.get("/menu", response_model=List[FoodItem], tags=["Menu"])
async def get_menu():
    """Get all menu items."""
    return get_all_menu_items()


@app.get("/menu/{item_id}", response_model=FoodItem, tags=["Menu"])
async def get_menu_item(item_id: int):
    """Get a specific menu item by ID."""
    item = get_menu_item_by_id(item_id)
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Menu item with ID {item_id} not found"
        )
    return item


@app.post("/menu", response_model=FoodItem, status_code=status.HTTP_201_CREATED, tags=["Menu"])
async def add_menu_item(item: FoodItemCreate):
    """Add a new menu item (staff only)."""
    try:
        new_item = create_menu_item(item)
        return new_item
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@app.put("/menu/{item_id}", response_model=FoodItem, tags=["Menu"])
async def update_menu_item_endpoint(item_id: int, item_update: FoodItemUpdate):
    """Update an existing menu item."""
    try:
        updated_item = update_menu_item(item_id, item_update)
        if not updated_item:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Menu item with ID {item_id} not found"
            )
        return updated_item
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@app.delete("/menu/{item_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Menu"])
async def remove_menu_item(item_id: int):
    """Remove a menu item from the menu."""
    success = delete_menu_item(item_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Menu item with ID {item_id} not found"
        )


@app.get("/menu/category/{category}", response_model=List[FoodItem], tags=["Menu"])
async def get_menu_by_category(category: FoodCategory):
    """Get menu items by category."""
    items = get_menu_items_by_category(category)
    return items


@app.get("/categories", response_model=List[str], tags=["Menu"])
async def get_categories():
    """Get all available food categories."""
    return [category.value for category in FoodCategory]


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000) 