# Food Menu Management API

A simple and robust FastAPI-based Food Menu Management system for restaurants. This API allows restaurant staff to manage their menu items and customers to view available food items.

## Features

- **Complete CRUD Operations**: Create, Read, Update, and Delete menu items
- **Advanced Validation**: Comprehensive data validation with custom business rules
- **Category Management**: Organize items by food categories
- **Computed Properties**: Automatic price categorization and dietary information
- **In-Memory Database**: Simple dictionary-based storage for easy testing
- **RESTful API**: Clean and intuitive API endpoints
- **Comprehensive Testing**: Full test suite covering all requirements

## Data Model

### FoodItem Model

Each food item includes:

- **id**: Auto-generated unique identifier
- **name**: String (3-100 characters, letters and spaces only)
- **description**: String (10-500 characters)
- **category**: Enum (appetizer, main_course, dessert, beverage, side_dish, salad)
- **price**: Decimal (positive, max 2 decimal places, $1.00-$100.00)
- **is_available**: Boolean (default: True)
- **preparation_time**: Integer (1-120 minutes)
- **ingredients**: List of strings (minimum 1 ingredient)
- **calories**: Optional integer (positive, if provided)
- **is_vegetarian**: Boolean (default: False)
- **is_spicy**: Boolean (default: False)

### Computed Properties

- **price_category**: "Budget" (<$10), "Mid-range" ($10-25), "Premium" (>$25)
- **dietary_info**: List of dietary restrictions (e.g., ["Vegetarian", "Spicy"])

## Custom Validations

1. **Name Validation**: Only letters and spaces allowed
2. **Price Range**: Must be between $1.00 and $100.00
3. **Category Restrictions**: Desserts and beverages cannot be spicy
4. **Ingredients**: At least one ingredient required
5. **Calorie Limits**: Vegetarian items must have < 800 calories
6. **Preparation Time**: Beverages must be prepared in ≤ 10 minutes

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd Food_mgmt_db
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python main.py
```

The API will be available at `http://localhost:8000`

## API Endpoints

### Root
- `GET /` - API information and available endpoints

### Menu Management
- `GET /menu` - Get all menu items
- `GET /menu/{item_id}` - Get specific menu item
- `POST /menu` - Add new menu item (staff only)
- `PUT /menu/{item_id}` - Update existing menu item
- `DELETE /menu/{item_id}` - Remove menu item from menu
- `GET /menu/category/{category}` - Get items by category
- `GET /categories` - Get all available categories

## Usage Examples

### Create a New Menu Item

```bash
curl -X POST "http://localhost:8000/menu" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Margherita Pizza",
    "description": "Classic Italian pizza with tomato sauce, mozzarella cheese, and fresh basil",
    "category": "main_course",
    "price": 18.99,
    "is_available": true,
    "preparation_time": 25,
    "ingredients": ["pizza dough", "tomato sauce", "mozzarella cheese", "fresh basil", "olive oil"],
    "calories": 850,
    "is_vegetarian": true,
    "is_spicy": false
  }'
```

### Get All Menu Items

```bash
curl -X GET "http://localhost:8000/menu"
```

### Get Items by Category

```bash
curl -X GET "http://localhost:8000/menu/category/main_course"
```

### Update a Menu Item

```bash
curl -X PUT "http://localhost:8000/menu/1" \
  -H "Content-Type: application/json" \
  -d '{
    "price": 20.99,
    "is_available": false
  }'
```

### Delete a Menu Item

```bash
curl -X DELETE "http://localhost:8000/menu/1"
```

## Testing

Run the comprehensive test suite:

```bash
pytest test_api.py -v
```

### Test Cases Covered

1. **Valid Data**: Creating a Margherita Pizza with all valid information
2. **Invalid Price**: Attempting to create item with price $0.50 (should fail)
3. **Invalid Category**: Marking a beverage as spicy (should fail)
4. **Missing Ingredients**: Creating item with empty ingredients list (should fail)
5. **Invalid Name**: Creating item with name "Pizza123!" (should fail)
6. **High Calorie Vegetarian**: Vegetarian item with ≥800 calories (should fail)
7. **Long Beverage Prep**: Beverage with >10 minute preparation time (should fail)
8. **CRUD Operations**: Complete Create, Read, Update, Delete functionality
9. **Category Filtering**: Getting items by specific categories
10. **Computed Properties**: Testing price categories and dietary info

## API Documentation

Once the server is running, you can access:

- **Interactive API Docs**: `http://localhost:8000/docs`
- **Alternative API Docs**: `http://localhost:8000/redoc`

## Sample Data

The API comes pre-loaded with sample menu items:

1. **Margherita Pizza** - Main course, vegetarian
2. **Chicken Caesar Salad** - Salad, non-vegetarian
3. **Chocolate Lava Cake** - Dessert, vegetarian
4. **Iced Latte** - Beverage, vegetarian
5. **Spicy Buffalo Wings** - Appetizer, spicy, non-vegetarian

## Error Handling

The API provides comprehensive error handling:

- **400 Bad Request**: Validation errors with detailed messages
- **404 Not Found**: Item not found when accessing by ID
- **422 Unprocessable Entity**: Pydantic validation errors

## Development

### Project Structure

```
Food_mgmt_db/
├── main.py          # FastAPI application and endpoints
├── models.py        # Pydantic models and validations
├── database.py      # In-memory database operations
├── test_api.py      # Comprehensive test suite
├── requirements.txt # Python dependencies
└── README.md        # This file
```

### Adding New Features

1. **New Validations**: Add validators to the Pydantic models in `models.py`
2. **New Endpoints**: Add routes to `main.py`
3. **Database Changes**: Modify `database.py` for new operations
4. **Tests**: Add corresponding tests in `test_api.py`

## License

This project is open source and available under the MIT License. 