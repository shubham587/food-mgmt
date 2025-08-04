from typing import Dict, List, Optional
from models import FoodItem, FoodItemCreate, FoodItemUpdate, FoodCategory

# In-memory database using dictionary
menu_db: Dict[int, FoodItem] = {}
current_id = 1


def get_next_id() -> int:
    """Generate the next unique ID for a food item."""
    global current_id
    current_id += 1
    return current_id - 1


def get_all_menu_items() -> List[FoodItem]:
    """Get all menu items."""
    return list(menu_db.values())


def get_menu_item_by_id(item_id: int) -> Optional[FoodItem]:
    """Get a specific menu item by ID."""
    return menu_db.get(item_id)


def create_menu_item(item: FoodItemCreate) -> FoodItem:
    """Create a new menu item."""
    global current_id
    new_id = current_id
    current_id += 1
    
    food_item = FoodItem(
        id=new_id,
        **item.dict()
    )
    
    menu_db[new_id] = food_item
    return food_item


def update_menu_item(item_id: int, item_update: FoodItemUpdate) -> Optional[FoodItem]:
    """Update an existing menu item."""
    if item_id not in menu_db:
        return None
    
    existing_item = menu_db[item_id]
    update_data = item_update.dict(exclude_unset=True)
    
    # Create updated item with existing data and new data
    updated_item = FoodItem(
        id=item_id,
        **{**existing_item.dict(), **update_data}
    )
    
    menu_db[item_id] = updated_item
    return updated_item


def delete_menu_item(item_id: int) -> bool:
    """Delete a menu item."""
    if item_id in menu_db:
        del menu_db[item_id]
        return True
    return False


def get_menu_items_by_category(category: FoodCategory) -> List[FoodItem]:
    """Get menu items by category."""
    return [item for item in menu_db.values() if item.category == category]


def initialize_sample_data():
    """Initialize the database with sample data for testing."""
    sample_items = [
        {
            "name": "Margherita Pizza",
            "description": "Classic Italian pizza with tomato sauce, mozzarella cheese, and fresh basil",
            "category": FoodCategory.MAIN_COURSE,
            "price": 18.99,
            "is_available": True,
            "preparation_time": 25,
            "ingredients": ["pizza dough", "tomato sauce", "mozzarella cheese", "fresh basil", "olive oil"],
            "calories": 850,
            "is_vegetarian": True,
            "is_spicy": False
        },
        {
            "name": "Chicken Caesar Salad",
            "description": "Fresh romaine lettuce with grilled chicken, parmesan cheese, and caesar dressing",
            "category": FoodCategory.SALAD,
            "price": 12.50,
            "is_available": True,
            "preparation_time": 15,
            "ingredients": ["romaine lettuce", "grilled chicken", "parmesan cheese", "caesar dressing", "croutons"],
            "calories": 320,
            "is_vegetarian": False,
            "is_spicy": False
        },
        {
            "name": "Chocolate Lava Cake",
            "description": "Warm chocolate cake with molten chocolate center, served with vanilla ice cream",
            "category": FoodCategory.DESSERT,
            "price": 8.99,
            "is_available": True,
            "preparation_time": 20,
            "ingredients": ["dark chocolate", "butter", "eggs", "flour", "sugar", "vanilla ice cream"],
            "calories": 450,
            "is_vegetarian": True,
            "is_spicy": False
        },
        {
            "name": "Iced Latte",
            "description": "Smooth espresso with cold milk and ice, perfect for hot days",
            "category": FoodCategory.BEVERAGE,
            "price": 4.50,
            "is_available": True,
            "preparation_time": 5,
            "ingredients": ["espresso", "cold milk", "ice"],
            "calories": 120,
            "is_vegetarian": True,
            "is_spicy": False
        },
        {
            "name": "Spicy Buffalo Wings",
            "description": "Crispy chicken wings tossed in spicy buffalo sauce with blue cheese dip",
            "category": FoodCategory.APPETIZER,
            "price": 14.99,
            "is_available": True,
            "preparation_time": 30,
            "ingredients": ["chicken wings", "buffalo sauce", "blue cheese", "celery sticks"],
            "calories": 650,
            "is_vegetarian": False,
            "is_spicy": True
        }
    ]
    
    for item_data in sample_items:
        create_menu_item(FoodItemCreate(**item_data)) 