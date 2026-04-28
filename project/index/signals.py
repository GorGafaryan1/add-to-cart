import os
from django.db.models.signals import pre_save,pre_delete,post_save
from django.dispatch import receiver
from .models import Product

@receiver(pre_delete, sender=Product)
def deletpicture(sender,instance,**kwargs):
    if instance.image and os.path.isfile(instance.image.path):
        os.remove(instance.image.path)

@receiver(pre_save, sender=Product)
def change_or_delete(sender,instance,**kwargs):
    if not instance.pk:
        return
    try:
        old_instance = Product.objects.get(pk = instance.pk).image
    except Product.DoesNotExist:
        return
    old_image = old_instance
    new_image = instance.image
    if old_image and old_image != new_image and os.path.isfile(old_image.path):
        os.remove(old_image.path)
    
