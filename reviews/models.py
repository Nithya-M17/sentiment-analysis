from django.db import models

class Review(models.Model):
    product_name = models.CharField(max_length=200)
    review_text = models.TextField()
    sentiment = models.CharField(max_length=20)

    def __str__(self):
        return self.product_name