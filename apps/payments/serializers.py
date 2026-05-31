from rest_framework import serializers
from apps.subscriptions.models import Subscription
from .models import Payment


class PaymentSerializer(serializers.ModelSerializer):
    subscription_id = serializers.PrimaryKeyRelatedField(source='subscription', queryset=Subscription.objects.none(), write_only=True)
    subscription = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Payment
        fields = ['id', 'subscription', 'subscription_id', 'amount', 'paid_at', 'status']
        read_only_fields = ['id', 'subscription']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            self.fields['subscription_id'].queryset = Subscription.objects.filter(user=request.user)
