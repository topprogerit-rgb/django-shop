from django.db import models
from django.contrib.auth.models import User


class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Product(models.Model):
    title = models.CharField(max_length=100)
    price = models.IntegerField()
    description = models.TextField()

    productImage = models.ImageField(
        upload_to='products/',
        blank=True,
        null=True
    )
likes = models.ManyToManyField(
    User,
    blank=True,
    related_name='liked_products'
)
category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE
    )

author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

def __str__(self):
        return self.title
class Comment(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='comments'
    )

    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    text = models.TextField()

    created = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.author.username
likes = models.ManyToManyField(User, blank=True)