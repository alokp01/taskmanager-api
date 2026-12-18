# tests/factories.py

import factory
from django.contrib.auth import get_user_model
from django.utils import timezone
from datetime import timedelta

from tasks.models import Task

User = get_user_model()


class UserFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = User

    username = factory.Sequence(lambda n: f"testuser{n}")
    email = factory.LazyAttribute(lambda obj: f"{obj.username}@example.com")
    password = factory.django.Password("pass123")


class TaskFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Task

    title = factory.Sequence(lambda n: f"Test Task {n}")
    description = "Task created by automated tests"
    owner = factory.SubFactory(UserFactory)
    status = "pending"
    priority = "medium"
    due_date = factory.LazyFunction(
        lambda: timezone.localdate() + timedelta(days=7)
    )