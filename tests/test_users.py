def test_create_user(client):
    payload = {"first_name": "Test", "last_name": "Desc test"}
    response = client.post("/users/", json=payload)

    assert response.status_code == 200

def test_get_user_by_id():
    # TODO
    pass

def test_get_all_users():
    # TODO
    pass

def test_update_user():
    # TODO
    pass

def test_delete_user():
    # TODO
    pass