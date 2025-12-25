from django.db import models

# Create your models here.


class Category(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    discount_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    quantity = models.PositiveIntegerField(default=1)
    def __str__(self):
        return self.name
class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='product_images')
    image = models.ImageField(upload_to="images/", blank=True, null=True)
    def __str__(self):
        return self.product.name

class ProductExtraInfo(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='extras')
    size = models.PositiveIntegerField()
    color = models.CharField(max_length=10)
    def __str__(self):
        return self.product.name