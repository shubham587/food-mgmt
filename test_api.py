import pytest
from fastapi.testclient import TestClient
from decimal import Decimal
from main import app
from models import FoodCategory

client = TestClient(app)


class TestFoodMenuAPI:
    """Test cases for the Food Menu Management API."""

    def test_get_all_menu_items(self):
        """Test getting all menu items."""
        response = client.get("/menu")
        assert response.status_code == 200
        items = response.json()
        assert isinstance(items, list)
        assert len(items) > 0

    def test_get_menu_item_by_id(self):
        """Test getting a specific menu item by ID."""
        # First get all items to find a valid ID
        response = client.get("/menu")
        items = response.json()
        if items:
            item_id = items[0]["id"]
            response = client.get(f"/menu/{item_id}")
            assert response.status_code == 200
            item = response.json()
            assert item["id"] == item_id

    def test_get_menu_item_invalid_id(self):
        """Test getting a menu item with invalid ID."""
        response = client.get("/menu/99999")
        assert response.status_code == 404

    def test_create_valid_menu_item(self):
        """Test creating a valid menu item (Margherita Pizza)."""
        valid_item = {
            "name": "Margherita Pizza",
            "description": "Classic Italian pizza with tomato sauce, mozzarella cheese, and fresh basil",
            "category": "main_course",
            "price": 18.99,
            "is_available": True,
            "preparation_time": 25,
            "ingredients": ["pizza dough", "tomato sauce", "mozzarella cheese", "fresh basil", "olive oil"],
            "calories": 850,
            "is_vegetarian": True,
            "is_spicy": False
        }
        response = client.post("/menu", json=valid_item)
        assert response.status_code == 201
        item = response.json()
        assert item["name"] == "Margherita Pizza"
        assert item["price_category"] == "Mid-range"
        assert "Vegetarian" in item["dietary_info"]

    def test_create_item_invalid_price(self):
        """Test creating item with invalid price ($0.50)."""
        invalid_item = {
            "name": "Test Item",
            "description": "A test item with invalid price",
            "category": "main_course",
            "price": 0.50,
            "is_available": True,
            "preparation_time": 20,
            "ingredients": ["ingredient1"],
            "is_vegetarian": False,
            "is_spicy": False
        }
        response = client.post("/menu", json=invalid_item)
        assert response.status_code == 400
        assert "Price must be between $1.00 and $100.00" in response.json()["detail"]

    def test_create_item_invalid_category_spicy(self):
        """Test creating a beverage marked as spicy (should fail)."""
        invalid_item = {
            "name": "Spicy Coffee",
            "description": "Coffee that is marked as spicy",
            "category": "beverage",
            "price": 5.00,
            "is_available": True,
            "preparation_time": 5,
            "ingredients": ["coffee", "milk"],
            "is_vegetarian": True,
            "is_spicy": True  # This should fail for beverages
        }
        response = client.post("/menu", json=invalid_item)
        assert response.status_code == 400
        assert "Desserts and beverages cannot be marked as spicy" in response.json()["detail"]

    def test_create_item_missing_ingredients(self):
        """Test creating item with empty ingredients list."""
        invalid_item = {
            "name": "Test Item",
            "description": "A test item with no ingredients",
            "category": "main_course",
            "price": 10.00,
            "is_available": True,
            "preparation_time": 20,
            "ingredients": [],  # Empty list should fail
            "is_vegetarian": False,
            "is_spicy": False
        }
        response = client.post("/menu", json=invalid_item)
        assert response.status_code == 400
        assert "At least one ingredient is required" in response.json()["detail"]

    def test_create_item_invalid_name(self):
        """Test creating item with invalid name containing numbers and special characters."""
        invalid_item = {
            "name": "Pizza123!",
            "description": "A test item with invalid name",
            "category": "main_course",
            "price": 10.00,
            "is_available": True,
            "preparation_time": 20,
            "ingredients": ["ingredient1"],
            "is_vegetarian": False,
            "is_spicy": False
        }
        response = client.post("/menu", json=invalid_item)
        assert response.status_code == 400
        assert "Name should only contain letters and spaces" in response.json()["detail"]

    def test_create_vegetarian_item_high_calories(self):
        """Test creating vegetarian item with calories >= 800 (should fail)."""
        invalid_item = {
            "name": "High Calorie Vegetarian",
            "description": "A vegetarian item with too many calories",
            "category": "main_course",
            "price": 15.00,
            "is_available": True,
            "preparation_time": 30,
            "ingredients": ["ingredient1", "ingredient2"],
            "calories": 850,
            "is_vegetarian": True,
            "is_spicy": False
        }
        response = client.post("/menu", json=invalid_item)
        assert response.status_code == 400
        assert "Vegetarian items should have calories < 800" in response.json()["detail"]

    def test_create_beverage_long_preparation_time(self):
        """Test creating beverage with preparation time > 10 minutes (should fail)."""
        invalid_item = {
            "name": "Complex Beverage",
            "description": "A beverage that takes too long to prepare",
            "category": "beverage",
            "price": 8.00,
            "is_available": True,
            "preparation_time": 15,  # Should be <= 10 for beverages
            "ingredients": ["ingredient1"],
            "is_vegetarian": True,
            "is_spicy": False
        }
        response = client.post("/menu", json=invalid_item)
        assert response.status_code == 400
        assert "Preparation time for beverages should be ≤ 10 minutes" in response.json()["detail"]

    def test_update_menu_item(self):
        """Test updating an existing menu item."""
        # First create an item
        item = {
            "name": "Test Item",
            "description": "A test item for updating",
            "category": "main_course",
            "price": 12.00,
            "is_available": True,
            "preparation_time": 20,
            "ingredients": ["ingredient1"],
            "is_vegetarian": False,
            "is_spicy": False
        }
        create_response = client.post("/menu", json=item)
        assert create_response.status_code == 201
        created_item = create_response.json()
        item_id = created_item["id"]

        # Update the item
        update_data = {
            "name": "Updated Test Item",
            "price": 15.00
        }
        update_response = client.put(f"/menu/{item_id}", json=update_data)
        assert update_response.status_code == 200
        updated_item = update_response.json()
        assert updated_item["name"] == "Updated Test Item"
        assert updated_item["price"] == 15.00

    def test_delete_menu_item(self):
        """Test deleting a menu item."""
        # First create an item
        item = {
            "name": "Item to Delete",
            "description": "An item that will be deleted",
            "category": "main_course",
            "price": 10.00,
            "is_available": True,
            "preparation_time": 20,
            "ingredients": ["ingredient1"],
            "is_vegetarian": False,
            "is_spicy": False
        }
        create_response = client.post("/menu", json=item)
        assert create_response.status_code == 201
        created_item = create_response.json()
        item_id = created_item["id"]

        # Delete the item
        delete_response = client.delete(f"/menu/{item_id}")
        assert delete_response.status_code == 204

        # Verify it's deleted
        get_response = client.get(f"/menu/{item_id}")
        assert get_response.status_code == 404

    def test_get_menu_by_category(self):
        """Test getting menu items by category."""
        response = client.get("/menu/category/main_course")
        assert response.status_code == 200
        items = response.json()
        assert isinstance(items, list)
        # All items should be main_course category
        for item in items:
            assert item["category"] == "main_course"

    def test_get_categories(self):
        """Test getting all available categories."""
        response = client.get("/categories")
        assert response.status_code == 200
        categories = response.json()
        assert isinstance(categories, list)
        expected_categories = ["appetizer", "main_course", "dessert", "beverage", "side_dish", "salad"]
        assert all(cat in categories for cat in expected_categories)

    def test_price_categories(self):
        """Test that price categories are computed correctly."""
        # Test budget item (< $10)
        budget_item = {
            "name": "Budget Item",
            "description": "A budget item",
            "category": "appetizer",
            "price": 5.00,
            "is_available": True,
            "preparation_time": 10,
            "ingredients": ["ingredient1"],
            "is_vegetarian": False,
            "is_spicy": False
        }
        response = client.post("/menu", json=budget_item)
        assert response.status_code == 201
        item = response.json()
        assert item["price_category"] == "Budget"

        # Test premium item (> $25)
        premium_item = {
            "name": "Premium Item",
            "description": "A premium item",
            "category": "main_course",
            "price": 30.00,
            "is_available": True,
            "preparation_time": 30,
            "ingredients": ["ingredient1"],
            "is_vegetarian": False,
            "is_spicy": False
        }
        response = client.post("/menu", json=premium_item)
        assert response.status_code == 201
        item = response.json()
        assert item["price_category"] == "Premium"

    def test_dietary_info(self):
        """Test that dietary info is computed correctly."""
        spicy_vegetarian_item = {
            "name": "Spicy Vegetarian",
            "description": "A spicy vegetarian item",
            "category": "main_course",
            "price": 15.00,
            "is_available": True,
            "preparation_time": 25,
            "ingredients": ["ingredient1"],
            "is_vegetarian": True,
            "is_spicy": True
        }
        response = client.post("/menu", json=spicy_vegetarian_item)
        assert response.status_code == 201
        item = response.json()
        dietary_info = item["dietary_info"]
        assert "Vegetarian" in dietary_info
        assert "Spicy" in dietary_info
        assert len(dietary_info) == 2


if __name__ == "__main__":
    pytest.main([__file__]) 