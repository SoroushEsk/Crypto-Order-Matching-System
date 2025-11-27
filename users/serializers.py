from rest_framework import serializers

from users.models import User


class UserRegistrationSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'password', 'balance']
        extra_kwargs = {
            'password': {'write_only': True},
            'balance': {'required': False}
        }
    def create(selfself, validated_data):
        if 'balance' not in validated_data:
            validated_data['balance'] = 0.00
        if validated_data['balance'] < 0.00:
            raise serializers.ValidationError('Balance cannot be negative')
        user = User.objects.create(**validated_data)
        return user


class BalanceIncreaseSerializer(serializers.Serializer):
    amount = serializers.DecimalField(
        max_digits=10,
        decimal_places=2,
        min_value=0.01
    )

    def validate_amount(self, value):
        if value <= 0:
            raise serializers.ValidationError("Amount must be positive")
        return value

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'balance', 'created_at']
        read_only_fields = ['id', 'created_at']