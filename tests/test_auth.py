def test_register_success(client):
    res = client.post("/auth/register", json={
        "email": "new@test.com",
        "username": "newuser",
        "password": "Test1234"
    })
    assert res.status_code == 201
    assert res.json()["email"] == "new@test.com"
    assert "password" not in res.json()

def test_register_duplicate_email(client, test_user):
    res = client.post("/auth/register", json={
        "email": "test@test.com",
        "username": "different",
        "password": "Test1234"
    })
    assert res.status_code == 400

def test_register_duplicate_username(client, test_user):
    res = client.post("/auth/register", json={
        "email": "different@test.com",
        "username": "testuser",
        "password": "Test1234"
    })
    assert res.status_code == 400

def test_login_success(client, test_user):
    res = client.post("/auth/login", json={
        "email": "test@test.com",
        "password": "Test1234"
    })
    assert res.status_code == 200
    assert "access_token" in res.json()

def test_login_wrong_password(client, test_user):
    res = client.post("/auth/login", json={
        "email": "test@test.com",
        "password": "wrongpassword"
    })
    assert res.status_code == 401

def test_get_me(client, auth_headers):
    res = client.get("/me", headers=auth_headers)
    assert res.status_code == 200
    assert res.json()["email"] == "test@test.com"

def test_get_me_no_token(client):
    res = client.get("/me")
    assert res.status_code == 401