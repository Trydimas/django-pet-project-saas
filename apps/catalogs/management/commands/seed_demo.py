from datetime import date, timedelta
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.utils import timezone

from apps.catalogs.models import Category, Tariff
from apps.notifications.models import Notification
from apps.payments.models import Payment
from apps.subscriptions.models import Subscription


class Command(BaseCommand):
    help = 'Создает демонстрационные данные SubControl'

    def handle(self, *args, **options):
        tariffs = [
            ('Free', Decimal('0.00'), {'subscriptions': 5, 'notifications': 'email'}),
            ('Pro', Decimal('299.00'), {'subscriptions': 100, 'notifications': 'email,push,telegram'}),
            ('Business', Decimal('999.00'), {'subscriptions': 1000, 'team': True}),
        ]
        for name, price, limits in tariffs:
            Tariff.objects.get_or_create(name=name, defaults={'price': price, 'limits_json': limits})

        categories = [
            ('Видео и музыка', 'media'),
            ('Облачные сервисы', 'cloud'),
            ('Обучение', 'education'),
            ('Рабочие инструменты', 'work'),
            ('Финансы', 'finance'),
        ]
        for name, icon in categories:
            Category.objects.get_or_create(name=name, defaults={'icon_code': icon})

        User = get_user_model()
        admin, _ = User.objects.get_or_create(email='admin@subcontrol.local', defaults={'is_staff': True, 'is_superuser': True})
        if not admin.has_usable_password():
            admin.set_password('admin12345')
            admin.save()

        pro = Tariff.objects.get(name='Pro')
        demo, created = User.objects.get_or_create(email='demo@subcontrol.local', defaults={'timezone': 'Europe/Moscow', 'tariff': pro})
        if created or not demo.has_usable_password():
            demo.set_password('demo12345')
            demo.save()

        cat_media = Category.objects.get(name='Видео и музыка')
        cat_cloud = Category.objects.get(name='Облачные сервисы')

        netflix, _ = Subscription.objects.get_or_create(
            user=demo,
            title='Netflix',
            defaults={
                'category': cat_media,
                'amount': Decimal('799.00'),
                'currency': 'RUB',
                'billing_period': Subscription.BillingPeriod.MONTHLY,
                'next_charge_date': date.today() + timedelta(days=10),
                'status': Subscription.Status.ACTIVE,
            },
        )
        cloud, _ = Subscription.objects.get_or_create(
            user=demo,
            title='Облачное хранилище',
            defaults={
                'category': cat_cloud,
                'amount': Decimal('249.00'),
                'currency': 'RUB',
                'billing_period': Subscription.BillingPeriod.MONTHLY,
                'next_charge_date': date.today() + timedelta(days=4),
                'status': Subscription.Status.ACTIVE,
            },
        )

        Payment.objects.get_or_create(subscription=netflix, paid_at=timezone.now() - timedelta(days=20), defaults={'amount': netflix.amount, 'status': Payment.Status.PAID})
        Notification.objects.get_or_create(subscription=cloud, send_at=timezone.now() + timedelta(days=2), defaults={'channel': Notification.Channel.EMAIL, 'status': Notification.Status.PLANNED})

        self.stdout.write(self.style.SUCCESS('Демонстрационные данные созданы.'))
