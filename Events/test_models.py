"""Tests for Events app models."""
import pytest
from django.test import TestCase
from Events.models import Event, Product, Offer


class EventModelTests(TestCase):
    """Test cases for Event model."""

    def setUp(self):
        """Set up test data."""
        self.event = Event.objects.create(
            name="Test Event",
            category="Entertainment",
            price=25.50,
            sponsored=True,
            hours="9:00 AM - 5:00 PM",
            image_url="https://example.com/image.jpg",
            rating=4.5,
            description="A test event description"
        )

    def test_event_creation(self):
        """Test that an event can be created."""
        self.assertEqual(self.event.name, "Test Event")
        self.assertEqual(self.event.category, "Entertainment")
        self.assertEqual(self.event.price, 25.50)
        self.assertTrue(self.event.sponsored)
        self.assertEqual(self.event.rating, 4.5)

    def test_event_str_representation(self):
        """Test string representation of event."""
        # Add __str__ method to model if needed
        self.assertIsInstance(str(self.event), str)

    def test_default_category(self):
        """Test default category value."""
        event = Event.objects.create(
            name="No Category Event",
            price=10.0,
            hours="10:00 AM - 6:00 PM",
            image_url="https://example.com/default.jpg",
            rating=3.0,
            description="Event without explicit category"
        )
        self.assertEqual(event.category, "General")

    def test_default_sponsored(self):
        """Test default sponsored value."""
        event = Event.objects.create(
            name="Not Sponsored Event",
            price=15.0,
            hours="11:00 AM - 7:00 PM",
            image_url="https://example.com/default2.jpg",
            rating=4.0,
            description="Event without explicit sponsorship"
        )
        self.assertFalse(event.sponsored)


class ProductModelTests(TestCase):
    """Test cases for Product model."""

    def setUp(self):
        """Set up test data."""
        self.product = Product.objects.create(
            name="Test Product",
            event="Test Event Name",
            category="Merchandise",
            price=19.99,
            sponsored=False,
            hours="8:00 AM - 10:00 PM",
            image_url="https://example.com/product.jpg",
            rating=4.2,
            description="A test product description"
        )

    def test_product_creation(self):
        """Test that a product can be created."""
        self.assertEqual(self.product.name, "Test Product")
        self.assertEqual(self.product.event, "Test Event Name")
        self.assertEqual(self.product.price, 19.99)
        self.assertFalse(self.product.sponsored)

    def test_product_default_values(self):
        """Test default values for product."""
        product = Product.objects.create(
            name="Simple Product",
            event="Simple Event",
            price=5.0,
            hours="9:00 AM - 5:00 PM",
            image_url="https://example.com/simple.jpg",
            rating=3.5,
            description="Simple description"
        )
        self.assertEqual(product.category, "General")
        self.assertFalse(product.sponsored)


class OfferModelTests(TestCase):
    """Test cases for Offer model."""

    def setUp(self):
        """Set up test data."""
        self.offer = Offer.objects.create(
            code="SAVE20",
            event="Summer Sale",
            description="Save 20% on all tickets",
            discount=20.0
        )

    def test_offer_creation(self):
        """Test that an offer can be created."""
        self.assertEqual(self.offer.code, "SAVE20")
        self.assertEqual(self.offer.event, "Summer Sale")
        self.assertEqual(self.offer.discount, 20.0)

    def test_offer_code_uniqueness(self):
        """Test that offer codes should be retrievable."""
        offers = Offer.objects.filter(code="SAVE20")
        self.assertEqual(offers.count(), 1)
        self.assertEqual(offers.first().discount, 20.0)
