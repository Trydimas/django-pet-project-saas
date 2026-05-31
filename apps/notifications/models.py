from django.db import models


class Notification(models.Model):
    class Channel(models.TextChoices):
        EMAIL = 'email', 'Email'
        PUSH = 'push', 'Push'
        TELEGRAM = 'telegram', 'Telegram'

    class Status(models.TextChoices):
        PLANNED = 'planned', 'Запланировано'
        SENT = 'sent', 'Отправлено'
        CANCELLED = 'cancelled', 'Отменено'
        ERROR = 'error', 'Ошибка'

    subscription = models.ForeignKey('subscriptions.Subscription', on_delete=models.CASCADE, related_name='notifications')
    channel = models.CharField(max_length=20, choices=Channel.choices, default=Channel.EMAIL)
    send_at = models.DateTimeField()
    sent_at = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PLANNED)

    class Meta:
        ordering = ['send_at']
        verbose_name = 'Уведомление'
        verbose_name_plural = 'Уведомления'

    def __str__(self):
        return f'{self.subscription.title} - {self.channel} - {self.status}'
