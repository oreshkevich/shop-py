from django.test import TestCase
from django.urls import reverse

from .models import Order, Product


class OrderCreateViewTests(TestCase):
    def setUp(self):
        self.product = Product.objects.create(
            name='Test product',
            desc='A product for testing',
            price=12.5,
            rating=5,
            stock=3,
        )

    def test_order_create_page_loads_without_product(self):
        response = self.client.get(reverse('order_create'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Оформление заказа')

    def test_catalog_and_product_detail_render_product_without_image(self):
        catalog_response = self.client.get(reverse('catalog'))
        detail_response = self.client.get(
            reverse('product_detail', args=[self.product.pk])
        )

        self.assertEqual(catalog_response.status_code, 200)
        self.assertContains(catalog_response, self.product.name)
        self.assertContains(catalog_response, 'Нет изображения')
        self.assertEqual(detail_response.status_code, 200)
        self.assertContains(detail_response, self.product.name)
        self.assertContains(detail_response, 'Оформить заказ')

    def test_order_create_page_preselects_product(self):
        response = self.client.get(
            reverse('order_create', args=[self.product.pk])
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.context['form']['product'].value(), self.product.pk
        )

    def test_post_creates_order_and_redirects(self):
        response = self.client.post(
            reverse('order_create', args=[self.product.pk]),
            {
                'product': self.product.pk,
                'delivery_address': '123 Main Street',
            },
        )

        self.assertRedirects(response, reverse('orders'))
        self.assertEqual(Order.objects.count(), 1)
        order = Order.objects.get()
        self.assertEqual(order.product, self.product)
        self.assertEqual(order.delivery_address, '123 Main Street')
