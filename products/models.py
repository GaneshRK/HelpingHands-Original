from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=200)

    # 🔥 MAIN IMAGE (3D VIEW BASE)
    main_image = models.ImageField(upload_to='products/main/')

    description = models.TextField()
    description1 = models.TextField()
    features = models.TextField()
    who_can_use = models.TextField()

    def __str__(self):
        return self.name


# 🔥 MULTIPLE IMAGES
class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='products/gallery/')

    def __str__(self):
        return f"{self.product.name} Image"