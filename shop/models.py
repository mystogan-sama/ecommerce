from cloudinary.models import CloudinaryField
from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)
    parent = models.ForeignKey('self', null=True, blank=True, on_delete=models.CASCADE, related_name='children')

    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    price = models.DecimalField(max_digits=12, decimal_places=2)
    stock = models.PositiveIntegerField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images')
    image = CloudinaryField('image', blank=True, null=True)  # ini akan simpan file, bukan hanya URL
    is_primary = models.BooleanField(default=False)

class Ad(models.Model):
    title = models.CharField(max_length=255)
    image_url = models.URLField()
    target_url = models.URLField()
    start_date = models.DateField()
    end_date = models.DateField()
    product = models.ForeignKey(Product, null=True, blank=True, on_delete=models.SET_NULL)
from django.db import models

# Create your models here.
