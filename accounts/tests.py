
from django.test import TestCase
from django.urls import reverse

from .forms import (
    UserRegistrationForm,
    DonationForm,
    RequestForm,
)
from .models import User, Organization, Category, Donation, Request


class DonationMatchHardeningTests(TestCase):

    def setUp(self):
        self.category, created = Category.objects.get_or_create(
            name="Books"
        )

        self.donor = User.objects.create_user(
            username="donor1",
            password="SecurePass123!",
            email="donor1@example.com",
            full_name="Donor One",
            contact_number="09123456789",
            role="donor",
        )

        self.other_donor = User.objects.create_user(
            username="donor2",
            password="SecurePass123!",
            email="donor2@example.com",
            full_name="Donor Two",
            contact_number="09987654321",
            role="donor",
        )

        self.organization_user = User.objects.create_user(
            username="organization1",
            password="SecurePass123!",
            email="org1@example.com",
            full_name="Organization One",
            contact_number="09111111111",
            role="organization",
        )

        self.organization = Organization.objects.create(
            user=self.organization_user,
            organization_name="Community Center",
        )

        self.other_organization_user = User.objects.create_user(
            username="organization2",
            password="SecurePass123!",
            email="org2@example.com",
            full_name="Organization Two",
            contact_number="09222222222",
            role="organization",
        )

        self.other_organization = Organization.objects.create(
            user=self.other_organization_user,
            organization_name="Helping Hands",
        )

        self.donation = Donation.objects.create(
            user=self.other_donor,
            category=self.category,
            item_name="School Books",
            description="Books for students",
            quantity=5,
            status="Active",
        )

        self.request = Request.objects.create(
            organization=self.other_organization,
            category=self.category,
            item_name="Notebooks",
            description="Notebooks for children",
            quantity=10,
            status="Active",
        )

    def test_valid_donor_registration(self):
        form = UserRegistrationForm(data={
            "full_name": "New Donor",
            "username": "newdonor",
            "email": "newdonor@example.com",
            "contact_number": "09123456780",
            "role": "donor",
            "password1": "SecurePass123!",
            "password2": "SecurePass123!",
        })

        self.assertTrue(form.is_valid())

        user = form.save()

        self.assertEqual(user.role, "donor")
        self.assertTrue(
            User.objects.filter(username="newdonor").exists()
        )

    def test_valid_organization_registration(self):
        form = UserRegistrationForm(data={
            "full_name": "New Organization",
            "username": "neworganization",
            "email": "neworg@example.com",
            "contact_number": "09123456780",
            "role": "organization",
            "organization_name": "New Community Center",
            "password1": "SecurePass123!",
            "password2": "SecurePass123!",
        })

        self.assertTrue(form.is_valid())

        user = form.save()

        self.assertTrue(
            Organization.objects.filter(
                user=user,
                organization_name="New Community Center",
            ).exists()
        )

    def test_duplicate_email_registration_is_rejected(self):
        form = UserRegistrationForm(data={
            "full_name": "Duplicate Donor",
            "username": "duplicatedonor",
            "email": "DONOR1@example.com",
            "contact_number": "09123456780",
            "role": "donor",
            "password1": "SecurePass123!",
            "password2": "SecurePass123!",
        })

        self.assertFalse(form.is_valid())
        self.assertIn("email", form.errors)

    def test_organization_name_is_required(self):
        form = UserRegistrationForm(data={
            "full_name": "New Organization",
            "username": "missingorgname",
            "email": "missingorg@example.com",
            "contact_number": "09123456780",
            "role": "organization",
            "organization_name": "",
            "password1": "SecurePass123!",
            "password2": "SecurePass123!",
        })

        self.assertFalse(form.is_valid())
        self.assertIn("organization_name", form.errors)

    def test_donation_quantity_below_one_is_rejected(self):
        form = DonationForm(data={
            "item_name": "School Supplies",
            "category": self.category.pk,
            "description": "School supplies donation",
            "quantity": 0,
            "status": "Active",
        })

        self.assertFalse(form.is_valid())
        self.assertIn("quantity", form.errors)

    def test_request_quantity_below_one_is_rejected(self):
        form = RequestForm(data={
            "item_name": "Food Packs",
            "category": self.category.pk,
            "description": "Food packs needed",
            "quantity": 0,
            "status": "Active",
        })

        self.assertFalse(form.is_valid())
        self.assertIn("quantity", form.errors)

    def test_explore_requires_login(self):
        response = self.client.get(reverse("explore"))

        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("login"), response.url)

    def test_donor_cannot_edit_another_donors_donation(self):
        self.client.force_login(self.donor)

        response = self.client.post(
            reverse(
                "edit_post",
                args=["donation", self.donation.pk],
            ),
            {
                "item_name": "Changed Books",
                "category": self.category.pk,
                "description": "Changed description",
                "quantity": 20,
                "status": "Active",
            },
        )

        self.assertEqual(response.status_code, 404)

        self.donation.refresh_from_db()
        self.assertEqual(self.donation.item_name, "School Books")

    def test_organization_cannot_edit_another_organizations_request(self):
        self.client.force_login(self.organization_user)

        response = self.client.post(
            reverse(
                "edit_post",
                args=["request", self.request.pk],
            ),
            {
                "item_name": "Changed Notebooks",
                "category": self.category.pk,
                "description": "Changed description",
                "quantity": 20,
                "status": "Active",
            },
        )

        self.assertEqual(response.status_code, 404)

        self.request.refresh_from_db()
        self.assertEqual(self.request.item_name, "Notebooks")

    def test_edit_post_rejects_get_request(self):
        self.client.force_login(self.other_donor)

        response = self.client.get(
            reverse(
                "edit_post",
                args=["donation", self.donation.pk],
            )
        )

        self.assertEqual(response.status_code, 405)

    def test_delete_post_rejects_get_request(self):
        self.client.force_login(self.other_donor)

        response = self.client.get(
            reverse(
                "delete_post",
                args=["donation", self.donation.pk],
            )
        )

        self.assertEqual(response.status_code, 405)

    def test_explore_keeps_selected_category_after_search(self):
        self.client.force_login(self.donor)

        response = self.client.get(
            reverse("explore"),
            {
                "search": "School",
                "category": str(self.category.pk),
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.context["selected_category"],
            str(self.category.pk),
        )
        self.assertEqual(response.context["donations"].count(), 1)
        self.assertEqual(response.context["requests"].count(), 0)

        self.assertRegex(
            response.content.decode(),
            rf'<option\s+value="{self.category.pk}"\s+selected',
        )
