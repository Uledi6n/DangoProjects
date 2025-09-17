from django.db import models

class BusinessMan(models.Model):
    name=models.CharField(max_length=120)
    email=models.EmailField(max_length=150)
    phone=models.CharField(max_length=15)
    password=models.CharField(max_length=150)
    address=models.TextField()
    profile=models.ImageField(
        upload_to="business/profile/",
        blank=False,
        null=False,
    )

class Products(models.Model):
    businessman=models.ForeignKey(
        BusinessMan,
        on_delete=models.CASCADE,
        related_name="products"
    )
    product_name=models.CharField(max_length=150)
    product_image=models.ImageField(
        upload_to="business/product_image/",
        blank=False,
        null=False
    )
    product_price=models.FloatField(
        default=0.0,
        blank=False,
        null=False
    )
    product_description=models.TextField()