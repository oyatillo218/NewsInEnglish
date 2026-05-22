from django.db import models


# Create your models here.
class Item(models.Model):
    category = models.ForeignKey("Category", on_delete=models.CASCADE, null=True)
    rasm = models.ImageField(upload_to='media')
    narxi = models.IntegerField()
    skidkasi = models.IntegerField()
    tavsifi = models.CharField(max_length=100)

    def __str__(self):
        return self.tavsifi
    
class CartItem(models.Model):
    cart = models.ForeignKey("Cart", on_delete=models.CASCADE)
    item = models.ForeignKey(Item, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)

    def __str__(self):
        return f"{self.quantity} x {self.item}"