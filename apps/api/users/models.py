from django.contrib.auth.base_user import BaseUserManager
from django.contrib.auth.models import AbstractUser 
from django.db import models

class CustomUserManager(BaseUserManager):
    def create_user(self, email, password, **extra_fields):
        if not email:
            raise ValueError(_("The account must be set"))
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save()
        return user
    
    def create_superuser(self, email, password, **extra_fields):

        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_active", True)

        if extra_fields.get("is_staff") is not True:
            raise ValueError(_("Superuser must have is_staff=True."))
        if extra_fields.get("is_superuser") is not True:
            raise ValueError(_("Superuser must have is_superuser=True."))
        return self.create_user(email, password, **extra_fields)


class User(AbstractUser):
    email = models.EmailField(
        unique=True,
        verbose_name="Почта"
    )

    last_name = models.CharField(
        max_length=150,
        blank=True,
        verbose_name="Фамилия"
    )

    first_name = models.CharField(
        max_length=150,
        blank=True,
        verbose_name="Имя"
    )

    middle_name = models.CharField(
        max_length=150,
        blank=True,
        verbose_name="Отчество"
    )

    username = None
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []
    objects = CustomUserManager()


    def __str__(self):
        return f"{self.id}, {self.full_name}"

    @property
    def full_name(self):
        """ФИО"""
        return f"{self.last_name} {self.first_name} {self.middle_name}"

    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"
        ordering = ("-id",)
