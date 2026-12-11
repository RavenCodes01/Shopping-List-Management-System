from django.db import models
from Category.models import Category

class Slist(models.Model):
    title = models.CharField(max_length=100)
    time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Sitem(models.Model):
    name = models.CharField(max_length=100)
    quantity = models.IntegerField(default=1)
    status = models.BooleanField(default=False)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    slist = models.ForeignKey(Slist, on_delete=models.CASCADE)

    def __str__(self):
        return self.name