from typing import Optional
import requests

DEFAULT_BASE = "https://petstore.swagger.io/v2"

def create_pet(base_url: str, pet: dict) -> requests.Response:
    return requests.post(f"{base_url}/pet", json=pet, timeout=10)

def update_pet_form(base_url: str, pet_id: int,
                    name: Optional[str] = None,
                    status: Optional[str] = None) -> requests.Response:
    data = {}
    if name is not None:
        data["name"] = name
    if status is not None:
        data["status"] = status
    # form update requires x-www-form-urlencoded
    return requests.post(
        f"{base_url}/pet/{pet_id}",
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        data=data, timeout=10
    )

def get_pet(base_url: str, pet_id: int) -> requests.Response:
    return requests.get(f"{base_url}/pet/{pet_id}", timeout=10)

def delete_pet(base_url: str, pet_id: int) -> requests.Response:
    return requests.delete(f"{base_url}/pet/{pet_id}", timeout=10)
