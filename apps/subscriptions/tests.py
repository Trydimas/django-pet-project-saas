from datetime import date, timedelta
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework.test import APIClient

from apps.catalogs.models import Category


class SubscriptionApiTest(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(email='user@test.local', password='password123')
        self.category = Category.objects.create(name='Видео', icon_code='media')
        self.client = APIClient()
        self.client.force_authenticate(self.user)

    def test_create_subscription(self):
        response = self.client.post('/api/v1/subscriptions/', {
            'category_id': self.category.id,
            'title': 'Test Service',
            'amount': Decimal('199.00'),
            'currency': 'RUB',
            'billing_period': 'monthly',
            'next_charge_date': date.today() + timedelta(days=7),
            'status': 'active',
        }, format='json')
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data['title'], 'Test Service')
