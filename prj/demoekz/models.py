from django.db import models # В этом файле все наследуется отсюда!!!

# Create your models here.
class ProductType(models.Model):
    type = models.CharField(max_length=100) # Аналог varchar из SQL
    coefficient = models.DecimalField(max_digits=10, decimal_places=2) # float с ограничениями

class MaterialType(models.Model):
    type = models.CharField(max_length=100)
    brak = models.DecimalField(max_digits=10, decimal_places=2)

class Product(models.Model):
    type = models.ForeignKey(ProductType, models.CASCADE) # Аналог Foreign key из SQL с ограничением CASCADE
    name = models.CharField(max_length=400)
    articul = models.CharField(max_length=20)
    min_price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self) -> str:
        return self.name


class Partner(models.Model):
    class PartnerType(models.TextChoices):
        ЗАО = 'ЗАО', 'ЗАО'
        ООО = 'ООО', 'ООО'
        ПАО = 'ПАО', 'ПАО'

    type = models.CharField(max_length=10, choices=PartnerType.choices, default=PartnerType.ООО) # тут задали перечисление (типо ограничение)
    name = models.CharField(max_length=200)
    director = models.CharField(max_length=200) # пока оставляем varchar потом если время будет изменить легко
    email = models.EmailField()
    phone = models.CharField(max_length=100)
    address = models.CharField(max_length=400)
    inn = models.CharField(max_length=100, blank=True, null=True) # даст не заполнять поле (оставить пустым)
    rating = models.IntegerField() # int из SQL

    def __str__(self) -> str:
        return self.name



class PartnerProduct(models.Model):
    product = models.ForeignKey(Product, models.CASCADE)
    partner = models.ForeignKey(Partner, models.CASCADE)
    quantity = models.DecimalField(max_digits=10, decimal_places=2)

