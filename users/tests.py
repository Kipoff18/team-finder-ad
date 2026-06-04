from django.test import Client, TestCase
from django.urls import reverse

from projects.models import Project
from users.models import User


class TeamFinderTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            email="test@example.com",
            password="password123",
            name="Test",
            surname="User",
            phone="+79160000001",
        )
        self.project = Project.objects.create(
            name="Test Project",
            description="Description",
            owner=self.user,
        )
        self.project.participants.add(self.user)
        self.client = Client()

    def test_project_list_page(self):
        response = self.client.get(reverse("projects:list"))
        self.assertEqual(response.status_code, 200)

    def test_register_and_login(self):
        response = self.client.post(
            reverse("users:register"),
            {
                "name": "New",
                "surname": "User",
                "email": "new@example.com",
                "password": "password123",
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, reverse("users:login"))
        self.assertTrue(User.objects.filter(email="new@example.com").exists())

    def test_toggle_favorite(self):
        self.client.login(username="test@example.com", password="password123")
        response = self.client.post(
            reverse("projects:toggle_favorite", kwargs={"project_id": self.project.pk}),
        )
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertTrue(data["favorited"])
        self.assertIn(self.project, self.user.favorites.all())
