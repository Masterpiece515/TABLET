from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    class Role(models.TextChoices):
        STUDENT = 'STUDENT', 'Студент'
        TEACHER = 'TEACHER', 'Преподаватель'
        DEAN = 'DEAN', 'Завуч'
        PARENT = 'PARENT', 'Родитель'

    role = models.CharField(
        max_length=50,
        choices=Role.choices,
        default=Role.STUDENT,
        verbose_name='Роль'
    )



