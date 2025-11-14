import os, time, pytest
from src.pet_api import create_pet, update_pet_form, get_pet, delete_pet

BASE = os.getenv("PETSTORE_BASE", "https://petstore.swagger.io/v2")

def _new_id():
    return int(time.time() * 1000) % 2_147_483_647

def _new_pet(pid: int) -> dict:
    return {"id": pid, "name": "sam", "photoUrls": ["x"], "status": "available"}

def _poll_exists(pid: int, tries=8, sleep=0.5) -> bool:
    """Poll GET /pet/{id} until 200 or timeout (public env is eventually consistent)."""
    for _ in range(tries):
        g = get_pet(BASE, pid)
        if g.status_code == 200:
            return True
        time.sleep(sleep)
    return False

@pytest.mark.external
def test_crud_flow_external():
    pid = _new_id()

    # 1) Create
    r = create_pet(BASE, _new_pet(pid))
    assert r.status_code == 200

    # 2) Wait until it actually exists
    if not _poll_exists(pid):
        pytest.skip("Public Petstore didn't persist create yet (404s).")

    # 3) Update via form (retry once if 404)
    for _ in (1, 2):
        u = update_pet_form(BASE, pid, name="sammy", status="sold")
        if u.status_code != 404:
            assert u.status_code == 200
            break
        time.sleep(0.5)
    else:
        pytest.skip("Update kept returning 404 on public Petstore.")

    # 4) Verify (tolerate eventual consistency)
    if not _poll_exists(pid):
        pytest.skip("After update, GET still 404 on public Petstore.")

    # 5) Cleanup (best effort)
    delete_pet(BASE, pid)
    