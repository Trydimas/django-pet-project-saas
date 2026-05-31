from rest_framework import serializers
from apps.catalogs.models import Category
from .models import Subscription


class SubscriptionSerializer(serializers.ModelSerializer):
    category_id = serializers.PrimaryKeyRelatedField(source='category', queryset=Category.objects.all(), write_only=True)
    category = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Subscription
        fields = [
            'id', 'category', 'category_id', 'title', 'amount', 'currency',
            'billing_period', 'next_charge_date', 'status', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'category']

    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)
