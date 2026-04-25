from django.db import models
from datetime import datetime
class Category(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class Sub_Category(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name

class ecommerce(models.Model):
       product_name = models.CharField(max_length=255,blank=True, null=True)
       product_short_description = models.CharField(max_length=500,blank=True, null=True)
       product_full_description = models.TextField(blank=True, null=True)
       image = models.ImageField(upload_to='',blank=True, null=True)
       qr_image = models.ImageField(upload_to="",blank=True, null=True)
       category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
       sub_category = models.ForeignKey(Sub_Category, on_delete=models.SET_NULL, null=True, blank=True)
       product_type = models.CharField(max_length=20,choices=[('Physical', 'Physical'),('Digital', 'Digital'),('Service', 'Service')])
       brand_manufacturer = models.CharField(max_length=150)
       model_number = models.CharField(max_length=100)
       sku = models.CharField(max_length=100, default=0)
       barcode_qr_code = models.CharField(max_length=200)
       base_price_mrp = models.FloatField(blank=True, null=True)
       selling_price = models.FloatField(blank=True, null=True)
       discount_type = models.CharField(max_length=20,choices=[('Flat', 'Flat'),('Percentage', 'Percentage')])
       discount_value = models.FloatField(blank=True, null=True)
       final_price = models.FloatField(blank=True, null=True)
       tax_category = models.CharField(max_length=20,choices=[('GST', 'GST'),('VAT', 'VAT')])
       tax_percentage = models.FloatField(blank=True, null=True)
       tax_inclusive_exclusive = models.CharField(max_length=20,choices=[('Inclusive', 'Inclusive'),('Exclusive', 'Exclusive')])
       cost_price = models.FloatField(blank=True, null=True)
       profit_margin = models.FloatField(blank=True, null=True)
       document_pdf = models.FileField( blank=True, null=True)
       document_doc = models.FileField( blank=True, null=True)


def __str__(self):
    return self.product_Name

