import pytest
from rest_framework.test import APIClient
from django.contrib.auth import get_user_model
User = get_user_model()

@pytest.mark.django_db
def test_product_crud():
    user = User.objects.create_user(username='u', password='pw')
    client = APIClient()
    # login
    token = client.post('/api/auth/token/', {'username':'u','password':'pw'}).json()['access']
    client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')
    # create product
    p = client.post('/api/shop/products/', {'sku':'SKU1','name':'One','price':'9.99','inventory':10})
    assert p.status_code == 201
    assert p.json()['sku'] == 'SKU1'