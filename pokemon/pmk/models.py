from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class products(models.Model):
    name=models.CharField(max_length=30)
    details=models.CharField(max_length=1000)
    price=models.DecimalField(max_digits=6,decimal_places=2)
    added=models.DateField()
    image=models.ImageField(upload_to='products',blank=True,null=True)

    def __str__(self):
        return self.name
    
class register(AbstractUser):
    name=models.CharField(max_length=100,default="")
    age=models.IntegerField(default=0)

    def __str__(self):
        return self.username

class Order(models.Model):
    user = models.ForeignKey(register, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    STATUS_CHOICES = (
        ('Pending', 'Pending'),
        ('Shipped', 'Shipped'),
        ('Delivered', 'Delivered'),
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    total_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    def __str__(self):
        return f"Order #{self.id}"


# Order Items
class OrderItem(models.Model):
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name='items'
    )

    product = models.ForeignKey(
        products,
        on_delete=models.CASCADE
    )

    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"

class Wishlist(models.Model):
    user = models.ForeignKey(
        register,
        on_delete=models.CASCADE
    )

    product = models.ForeignKey(
        products,
        on_delete=models.CASCADE
    )

    added_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.product.name}"

class Cart(models.Model):
    user = models.ForeignKey(
        register,
        on_delete=models.CASCADE
    )

    product = models.ForeignKey(
        products,
        on_delete=models.CASCADE
    )

    quantity = models.PositiveIntegerField(default=1)

    added_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.product.name}"
