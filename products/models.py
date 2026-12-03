from django.db import models


class Product(models.Model):
    name = models.CharField(max_length=200)
    price = models.PositiveBigIntegerField()
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def str(self):
        return self.name

