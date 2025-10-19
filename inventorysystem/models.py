from django.db import models

# Create your models here.
class Add(models.Model):
    product_id=models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField()
    class Meta:
        db_table="Addproducts"
