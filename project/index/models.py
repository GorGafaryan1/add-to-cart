from django.db import models

class Product(models.Model):
    name = models.CharField(verbose_name='Name product',max_length=50)
    price = models.DecimalField(verbose_name='Price product',max_digits=10,decimal_places=2)
    discount_price = models.DecimalField(verbose_name='Discount price',max_digits=10,decimal_places=2,blank=True,null=True)
    image = models.ImageField(verbose_name='Image product',upload_to='product_image/',blank=True)
    count  = models.IntegerField(verbose_name='Apranqi qanak')
    
    def __str__(self):
        return f"{self.name} {self.price} dr"