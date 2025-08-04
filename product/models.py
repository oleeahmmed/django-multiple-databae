from django.db import models

class ItemCategory(models.Model):
    # Company এর সাথে ForeignKey এর পরিবর্তে code/name
    company_code = models.CharField(max_length=20, db_index=True, verbose_name="Company Code")
    company_name = models.CharField(max_length=200, verbose_name="Company Name")
    
    category_code = models.CharField(max_length=50, unique=True, db_index=True, verbose_name="Category Code")
    name = models.CharField(max_length=200, verbose_name="Category Name")
    description = models.TextField(blank=True, verbose_name="Description")
    is_active = models.BooleanField(default=True, verbose_name="Is Active")
    
    # CustomUser এর সাথে ForeignKey এর পরিবর্তে employee_id/username
    created_by_employee_id = models.CharField(max_length=50, blank=True, verbose_name="Created By Employee ID")
    created_by_username = models.CharField(max_length=150, blank=True, verbose_name="Created By Username")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Item Category"
        verbose_name_plural = "Item Categories"
        unique_together = ('company_code', 'category_code')

    def __str__(self):
        return f"{self.category_code} - {self.name}"

class Item(models.Model):
    ITEM_TYPE_CHOICES = (
        ('fabric', 'Fabric'),
        ('trim', 'Trim'),
        ('accessory', 'Accessory'),
        ('finished_goods', 'Finished Goods'),
        ('raw_material', 'Raw Material'),
    )

    # Company এর সাথে ForeignKey এর পরিবর্তে code/name
    company_code = models.CharField(max_length=20, db_index=True, verbose_name="Company Code")
    company_name = models.CharField(max_length=200, verbose_name="Company Name")
    
    item_code = models.CharField(max_length=50, unique=True, db_index=True, verbose_name="Item Code")
    item_name = models.CharField(max_length=200, verbose_name="Item Name")
    
    # ItemCategory এর সাথে ForeignKey এর পরিবর্তে code/name
    category_code = models.CharField(max_length=50, db_index=True, verbose_name="Category Code")
    category_name = models.CharField(max_length=200, verbose_name="Category Name")
    
    item_type = models.CharField(max_length=20, choices=ITEM_TYPE_CHOICES, verbose_name="Item Type")
    unit = models.CharField(max_length=20, verbose_name="Unit")
    unit_price = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name="Unit Price")
    minimum_stock = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name="Minimum Stock")
    description = models.TextField(blank=True, verbose_name="Description")
    is_active = models.BooleanField(default=True, verbose_name="Is Active")
    
    # CustomUser এর সাথে ForeignKey এর পরিবর্তে employee_id/username
    created_by_employee_id = models.CharField(max_length=50, blank=True, verbose_name="Created By Employee ID")
    created_by_username = models.CharField(max_length=150, blank=True, verbose_name="Created By Username")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Item"
        verbose_name_plural = "Items"
        unique_together = ('company_code', 'item_code')

    def __str__(self):
        return f"{self.item_code} - {self.item_name}"
