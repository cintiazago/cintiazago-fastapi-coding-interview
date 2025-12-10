def test_create_course(client):
    payload = {"title": "Test", "description": "Desc test"}
    response = client.post("/courses/", json=payload)

    assert response.status_code == 200

    data = response.json()
    assert data["title"] == payload["title"]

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