"""Tests for Places app models."""
import pytest
from django.test import TestCase
from Places.models import Places


class PlacesModelTests(TestCase):
    """Test cases for Places model."""

    def setUp(self):
        """Set up test data."""
        self.place = Places.objects.create(
            name="Test Restaurant",
            category="Restaurant",
            price="$$",
            sponsored=True,
            hours="11:00 AM - 10:00 PM",
            image_url="https://example.com/restaurant.jpg",
            rating=4.5,
            description="A great place to eat"
        )

    def test_place_creation(self):
        """Test that a place can be created."""
        self.assertEqual(self.place.name, "Test Restaurant")
        self.assertEqual(self.place.category, "Restaurant")
        self.assertEqual(self.place.price, "$$")
        self.assertTrue(self.place.sponsored)
        self.assertEqual(self.place.rating, 4.5)

    def test_place_str_representation(self):
        """Test string representation of place."""
        self.assertIsInstance(str(self.place), str)

    def test_default_category(self):
        """Test default category value."""
        place = Places.objects.create(
            name="Generic Place",
            price="$",
            hours="9:00 AM - 5:00 PM",
            image_url="https://example.com/generic.jpg",
            rating=3.5,
            description="A generic place"
        )
        self.assertEqual(place.category, "General")

    def test_default_price(self):
        """Test default price value."""
        place = Places.objects.create(
            name="Affordable Place",
            category="Cafe",
            hours="7:00 AM - 7:00 PM",
            image_url="https://example.com/cafe.jpg",
            rating=4.0,
            description="An affordable cafe"
        )
        self.assertEqual(place.price, "$")

    def test_default_sponsored(self):
        """Test default sponsored value."""
        place = Places.objects.create(
            name="Non-Sponsored Place",
            price="$$$",
            hours="5:00 PM - 11:00 PM",
            image_url="https://example.com/fancy.jpg",
            rating=4.8,
            description="A fancy restaurant"
        )
        self.assertFalse(place.sponsored)

    def test_price_levels(self):
        """Test different price levels."""
        cheap = Places.objects.create(
            name="Cheap Eats",
            price="$",
            hours="24/7",
            image_url="https://example.com/cheap.jpg",
            rating=3.0,
            description="Budget friendly"
        )
        expensive = Places.objects.create(
            name="Fine Dining",
            price="$$$$",
            hours="6:00 PM - 10:00 PM",
            image_url="https://example.com/fine.jpg",
            rating=5.0,
            description="Luxury experience"
        )
        self.assertEqual(cheap.price, "$")
        self.assertEqual(expensive.price, "$$$$")

    def test_rating_range(self):
        """Test that ratings are stored correctly."""
        self.assertGreaterEqual(self.place.rating, 0.0)
        self.assertLessEqual(self.place.rating, 5.0)
