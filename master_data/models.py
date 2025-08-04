from django.db import models
from django.contrib.auth.models import AbstractUser, Group, Permission

class Company(models.Model):
    company_code = models.CharField(max_length=20, unique=True, db_index=True, verbose_name="Company Code")
    name = models.CharField(max_length=200, verbose_name="Company Name")
    address = models.TextField(blank=True, verbose_name="Address")
    phone = models.CharField(max_length=20, blank=True, verbose_name="Phone")
    email = models.EmailField(blank=True, verbose_name="Email")
    is_active = models.BooleanField(default=True, verbose_name="Is Active")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Company"
        verbose_name_plural = "Companies"

    def __str__(self):
        return f"{self.company_code} - {self.name}"

class CustomUser(AbstractUser):
    company_code = models.CharField(max_length=20, db_index=True, verbose_name="Company Code")
    company_name = models.CharField(max_length=200, verbose_name="Company Name")
    employee_id = models.CharField(max_length=50, blank=True, verbose_name="Employee ID")
    phone = models.CharField(max_length=20, blank=True, verbose_name="Phone")
    designation = models.CharField(max_length=100, blank=True, verbose_name="Designation")
    is_company_owner = models.BooleanField(default=False, verbose_name="Is Company Owner")

    # Add unique related_name to avoid clashes with auth.User
    groups = models.ManyToManyField(
        Group,
        verbose_name=('groups'),
        blank=True,
        help_text=(
            'The groups this user belongs to. A user will get all permissions '
            'granted to each of their groups.'
        ),
        related_name="custom_user_set", # <--- এখানে পরিবর্তন
        related_query_name="custom_user",
    )
    user_permissions = models.ManyToManyField(
        Permission,
        verbose_name=('user permissions'),
        blank=True,
        help_text=('Specific permissions for this user.'),
        related_name="custom_user_permissions_set", # <--- এখানে পরিবর্তন
        related_query_name="custom_user",
    )

    class Meta:
        verbose_name = "Custom User"
        verbose_name_plural = "Custom Users"

    def __str__(self):
        return f"{self.username} ({self.company_name})"
