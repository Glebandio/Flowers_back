"""Проверка эндпоинта управления витринными флагами (bestseller / is_new)."""
from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework.test import APITestCase

from apps.catalog.models import Product, ProductType


class ShowcaseFlagsApiTests(APITestCase):
    def setUp(self):
        self.staff = get_user_model().objects.create_user(
            username="manager", password="secret12345", is_staff=True
        )
        self.product = Product.objects.create(
            name="Роза тестовая",
            slug="roza-testovaya",
            product_type=ProductType.FLOWER,
            price="100.00",
        )
        self.url = reverse("admin-product-showcase-flags", kwargs={"slug": self.product.slug})

    def test_requires_staff(self):
        response = self.client.patch(self.url, {"bestseller": True}, format="json")
        self.assertIn(response.status_code, (401, 403))
        self.assertFalse(Product.objects.get(pk=self.product.pk).bestseller)

    def test_toggles_bestseller(self):
        self.client.force_authenticate(self.staff)
        response = self.client.patch(self.url, {"bestseller": True}, format="json")
        self.assertEqual(response.status_code, 200)
        self.assertTrue(Product.objects.get(pk=self.product.pk).bestseller)
        self.assertFalse(Product.objects.get(pk=self.product.pk).is_new)

    def test_toggles_is_new(self):
        self.client.force_authenticate(self.staff)
        response = self.client.patch(self.url, {"is_new": True}, format="json")
        self.assertEqual(response.status_code, 200)
        self.assertTrue(Product.objects.get(pk=self.product.pk).is_new)

    def test_empty_payload_is_rejected(self):
        self.client.force_authenticate(self.staff)
        response = self.client.patch(self.url, {}, format="json")
        self.assertEqual(response.status_code, 400)
