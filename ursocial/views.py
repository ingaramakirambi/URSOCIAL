from django.shortcuts import render

from django.contrib.auth import get_user_model

User = get_user_model()


def create_user_from_data(data: dict):
    """Create a user from validated/serialized input data."""
    payload = dict(data)
    password = payload.pop("password")

    return User.objects.create_user(
        password=password,
        **payload,
    )