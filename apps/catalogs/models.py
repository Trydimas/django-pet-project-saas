from django.db import models


class Tariff(models.Model):
    name = models.CharField(max_length=100, unique=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    limits_json = models.JSONField(default=dict, blank=True)

    class Meta:
        ordering = ['price', 'name']
        verbose_name = 'Тариф SaaS'
        verbose_name_plural = 'Тарифы SaaS'

    def __str__(self):
        return self.name


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    icon_code = models.CharField(max_length=64, blank=True)

    class Meta:
        ordering = ['name']
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'

    def __str__(self):
        return self.name
