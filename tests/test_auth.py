import pytest
from django.urls import reverse
from rest_framework.test import APIClient

@pytest.mark.django_db
def test_register_and_token():
    client = APIClient()
    resp = client.post('/api/auth/register/', {'username':'test','email':'t@example.com','password':'pass1234'})
    assert resp.status_code == 201
    token_resp = client.post('/api/auth/token/', {'username':'test','password':'pass1234'})
    assert token_resp.status_code == 200
    assert 'access' in token_resp.json()