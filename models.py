from django.db import models

# Create your models here.


class Order(models.Model):
    items = models.TextField()  # store as JSON
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order {self.id}"
