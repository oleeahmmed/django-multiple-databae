from django.db import models

class Buyer(models.Model):
    # Company এর সাথে ForeignKey এর পরিবর্তে code/name
    company_code = models.CharField(max_length=20, db_index=True, verbose_name="Company Code")
    company_name = models.CharField(max_length=200, verbose_name="Company Name")
    
    buyer_code = models.CharField(max_length=50, unique=True, db_index=True, verbose_name="Buyer Code")
    name = models.CharField(max_length=200, verbose_name="Buyer Name")
    country = models.CharField(max_length=100, blank=True, verbose_name="Country")
    contact_person = models.CharField(max_length=100, blank=True, verbose_name="Contact Person")
    phone = models.CharField(max_length=20, blank=True, verbose_name="Phone")
    email = models.EmailField(blank=True, verbose_name="Email")
    address = models.TextField(blank=True, verbose_name="Address")
    is_active = models.BooleanField(default=True, verbose_name="Is Active")
    
    # CustomUser এর সাথে ForeignKey এর পরিবর্তে employee_id/username
    created_by_employee_id = models.CharField(max_length=50, blank=True, verbose_name="Created By Employee ID")
    created_by_username = models.CharField(max_length=150, blank=True, verbose_name="Created By Username")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Buyer"
        verbose_name_plural = "Buyers"
        unique_together = ('company_code', 'buyer_code') # কোম্পানি এবং কাস্টমার কোড মিলে ইউনিক হবে

    def __str__(self):
        return f"{self.buyer_code} - {self.name}"
