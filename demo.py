#!/usr/bin/env python3
"""
Demo script for the Food Menu Management API
This script demonstrates all the functionality and test cases mentioned in the problem statement.
"""

import requests
import json
from decimal import Decimal

BASE_URL = "http://localhost:8000"


def print_response(response, title):
    """Print formatted response."""
    print(f"\n{'='*50}")
    print(f"{title}")
    print(f"{'='*50}")
    print(f"Status Code: {response.status_code}")
    if response.status_code != 204:  # No content for DELETE
        try:
            print(f"Response: {json.dumps(response.json(), indent=2)}")
        except:
            print(f"Response: {response.text}")
    print()


def test_valid_data():
    """Test Case 1: Valid Data - Create a Margherita Pizza with all valid information"""
    print("🧪 Test Case 1: Valid Data - Margherita Pizza")
    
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
    
    response = requests.post(f"{BASE_URL}/menu", json=valid_item)
    print_response(response, "✅ Valid Data Test - Should Succeed")
    return response.json()["id"] if response.status_code == 201 else None


def test_invalid_price():
    """Test Case 2: Invalid Price - Try to create item with price $0.50 (should fail)"""
    print("🧪 Test Case 2: Invalid Price - $0.50")
    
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
    
    response = requests.post(f"{BASE_URL}/menu", json=invalid_item)
    print_response(response, "❌ Invalid Price Test - Should Fail")


def test_invalid_category_spicy():
    """Test Case 3: Invalid Category - Try to mark a beverage as spicy (should fail)"""
    print("🧪 Test Case 3: Invalid Category - Spicy Beverage")
    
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
    
    response = requests.post(f"{BASE_URL}/menu", json=invalid_item)
    print_response(response, "❌ Invalid Category Test - Should Fail")


def test_missing_ingredients():
    """Test Case 4: Missing Ingredients - Try to create item with empty ingredients list"""
    print("🧪 Test Case 4: Missing Ingredients - Empty List")
    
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
    
    response = requests.post(f"{BASE_URL}/menu", json=invalid_item)
    print_response(response, "❌ Missing Ingredients Test - Should Fail")


def test_invalid_name():
    """Test Case 5: Invalid Name - Try to create item with name 'Pizza123!' (should fail)"""
    print("🧪 Test Case 5: Invalid Name - 'Pizza123!'")
    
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
    
    response = requests.post(f"{BASE_URL}/menu", json=invalid_item)
    print_response(response, "❌ Invalid Name Test - Should Fail")


def test_vegetarian_high_calories():
    """Test Case 6: High Calorie Vegetarian - Vegetarian item with ≥800 calories (should fail)"""
    print("🧪 Test Case 6: High Calorie Vegetarian - ≥800 calories")
    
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
    
    response = requests.post(f"{BASE_URL}/menu", json=invalid_item)
    print_response(response, "❌ High Calorie Vegetarian Test - Should Fail")


def test_beverage_long_prep():
    """Test Case 7: Long Beverage Prep - Beverage with >10 minute preparation time (should fail)"""
    print("🧪 Test Case 7: Long Beverage Prep - >10 minutes")
    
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
    
    response = requests.post(f"{BASE_URL}/menu", json=invalid_item)
    print_response(response, "❌ Long Beverage Prep Test - Should Fail")


def test_api_endpoints():
    """Test all API endpoints"""
    print("🌐 Testing All API Endpoints")
    
    # Get all menu items
    response = requests.get(f"{BASE_URL}/menu")
    print_response(response, "📋 Get All Menu Items")
    
    # Get categories
    response = requests.get(f"{BASE_URL}/categories")
    print_response(response, "📂 Get All Categories")
    
    # Get items by category
    response = requests.get(f"{BASE_URL}/menu/category/main_course")
    print_response(response, "🍽️ Get Items by Category (main_course)")
    
    # Get specific item (if available)
    response = requests.get(f"{BASE_URL}/menu")
    items = response.json()
    if items:
        item_id = items[0]["id"]
        response = requests.get(f"{BASE_URL}/menu/{item_id}")
        print_response(response, f"🔍 Get Specific Item (ID: {item_id})")
        
        # Test computed properties
        item = response.json()
        print(f"💰 Price Category: {item.get('price_category', 'N/A')}")
        print(f"🥗 Dietary Info: {item.get('dietary_info', 'N/A')}")


def test_crud_operations():
    """Test CRUD operations"""
    print("🔄 Testing CRUD Operations")
    
    # Create
    test_item = {
        "name": "Demo Item",
        "description": "A demo item for testing CRUD operations",
        "category": "appetizer",
        "price": 9.99,
        "is_available": True,
        "preparation_time": 15,
        "ingredients": ["demo ingredient"],
        "is_vegetarian": False,
        "is_spicy": True
    }
    
    response = requests.post(f"{BASE_URL}/menu", json=test_item)
    print_response(response, "➕ Create Item")
    
    if response.status_code == 201:
        created_item = response.json()
        item_id = created_item["id"]
        
        # Read
        response = requests.get(f"{BASE_URL}/menu/{item_id}")
        print_response(response, "📖 Read Item")
        
        # Update
        update_data = {
            "name": "Updated Demo Item",
            "price": 12.99
        }
        response = requests.put(f"{BASE_URL}/menu/{item_id}", json=update_data)
        print_response(response, "✏️ Update Item")
        
        # Delete
        response = requests.delete(f"{BASE_URL}/menu/{item_id}")
        print_response(response, "🗑️ Delete Item")
        
        # Verify deletion
        response = requests.get(f"{BASE_URL}/menu/{item_id}")
        print_response(response, "🔍 Verify Deletion (Should be 404)")


def main():
    """Run all demo tests"""
    print("🚀 Food Menu Management API Demo")
    print("Starting comprehensive demonstration...")
    
    try:
        # Test all validation cases
        test_valid_data()
        test_invalid_price()
        test_invalid_category_spicy()
        test_missing_ingredients()
        test_invalid_name()
        test_vegetarian_high_calories()
        test_beverage_long_prep()
        
        # Test API endpoints
        test_api_endpoints()
        
        # Test CRUD operations
        test_crud_operations()
        
        print("\n🎉 Demo completed successfully!")
        print("📚 Check the API documentation at: http://localhost:8000/docs")
        
    except requests.exceptions.ConnectionError:
        print("❌ Error: Could not connect to the API server.")
        print("💡 Make sure the server is running with: python main.py")
    except Exception as e:
        print(f"❌ Error: {e}")


if __name__ == "__main__":
    main() 