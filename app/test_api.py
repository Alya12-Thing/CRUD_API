import requests

BASE_URL = "http://127.0.0.1:8000/docs#/"

def test_create_item(name, description):
    response = requests.post(f"{BASE_URL}/items/", json={
        "name": name,
        "description": description
    })
    print("CREATE:", response.status_code, response.json())
    return response.json()["id"]

def test_read_item(item_id):
    response = requests.get(f"{BASE_URL}/items/{item_id}")
    print("READ:", response.status_code, response.json())

def test_update_item(item_id, name, description):
    response = requests.put(f"{BASE_URL}/items/{item_id}", json={
        "name": name,
        "description": description
    })
    print("UPDATE:", response.status_code, response.json())

def test_delete_item(item_id):
    response = requests.delete(f"{BASE_URL}/items/{item_id}")
    print("DELETE:", response.status_code, response.json())

def test_list_items():
    response = requests.get(f"{BASE_URL}/items/")
    print("LIST ALL:", response.status_code, response.json())

def run_tests():
    # Create two items
    sword_id = test_create_item("Sword", "Sharp blade")
    shield_id = test_create_item("Shield", "Protective gear")

    # List all items
    test_list_items()

    # Read one item
    test_read_item(sword_id)

    # Update one item
    test_update_item(sword_id, "Sword", "Legendary blade")

    # Delete one item
    test_delete_item(shield_id)

    # Final list
    test_list_items()

if __name__ == "__main__":
    run_tests()
