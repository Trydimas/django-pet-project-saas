from django.db import models


class Payment(models.Model):
    class Status(models.TextChoices):
        PAID = 'paid', 'Оплачен'
        FAILED = 'failed', 'Ошибка'
        REFUNDED = 'refunded', 'Возвращен'

    subscription = models.ForeignKey('subscriptions.Subscription', on_delete=models.CASCADE, related_name='payments')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    paid_at = models.DateTimeField()
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PAID)

    class Meta:
        ordering = ['-paid_at']
        verbose_name = 'Платеж'
        verbose_name_plural = 'Платежи'

    def __str__(self):
        return f'{self.subscription.title}: {self.amount}'
