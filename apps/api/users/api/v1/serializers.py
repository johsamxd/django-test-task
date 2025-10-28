from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer, TokenRefreshSerializer

from users.models import User


class UserDtoSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            "email",
            "first_name",
            "middle_name",
            "last_name",
        ]


class LoginSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)

        token['email'] = user.email
        token['first_name'] = user.first_name
        token['middle_name'] = user.middle_name
        token['last_name'] = user.last_name

        return token
    

class RefreshTokenSerializer(TokenRefreshSerializer):
    refresh = serializers.CharField(required=True)

    def validate(self, attrs):    
        data = super().validate(attrs)
        return data
    

class UserUpdatePasswordSerializer(serializers.Serializer):
    old_password = serializers.CharField(write_only=True)
    new_password = serializers.CharField(write_only=True)
    new_password_confirmation = serializers.CharField(write_only=True)

    def validate_old_password(self, value):
        user = self.context["request"].user
        if not user.check_password(value):
            raise serializers.ValidationError("Неверный пароль")
        return value

    def validate_new_password_confirmation(self, value):
        new_password = self.initial_data.get("new_password")
        new_password_confirmation = self.initial_data.get("new_password_confirmation")
        if new_password != new_password_confirmation:
            raise serializers.ValidationError("Пароли не совпадают")
        return value

    def update(self, instance, validated_data):
        instance.set_password(validated_data["new_password"])
        instance.save()
        return instance

