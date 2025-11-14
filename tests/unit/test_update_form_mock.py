import responses
from src.pet_api import update_pet_form

BASE = "https://petstore.swagger.io/v2"

@responses.activate
def test_update_form_happy():
    url = f"{BASE}/pet/123"
    responses.add(responses.POST, url, json={"code":200,"message":"123"}, status=200)
    r = update_pet_form(BASE, 123, "sam", "sold")
    assert r.status_code == 200

@responses.activate
def test_update_form_404():
    url = f"{BASE}/pet/99999999"
    responses.add(responses.POST, url, json={"code":404,"message":"not found"}, status=404)
    r = update_pet_form(BASE, 99999999, "sam", "sold")
    assert r.status_code == 404

@responses.activate
def test_update_form_only_name():
    url = f"{BASE}/pet/777"
    responses.add(responses.POST, url, json={"code":200,"message":"777"}, status=200)
    r = update_pet_form(BASE, 777, name="sammy")
    assert r.status_code == 200
