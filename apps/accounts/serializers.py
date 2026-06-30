from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.tokens import RefreshToken


class RegisterSerializer(serializers.ModelSerializer):
    phone = serializers.CharField(source="username", max_length=150)
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = ("id", "phone", "first_name", "last_name", "password")

    def validate_phone(self, value):
        normalized_phone = value.strip()
        if User.objects.filter(username=normalized_phone).exists():
            raise serializers.ValidationError("Пользователь с таким номером телефона уже существует.")
        return normalized_phone

    def create(self, validated_data):
        password = validated_data.pop("password")
        user = User(**validated_data)
        user.set_password(password)
        user.save()
        return user

    def to_representation(self, instance):
        return {
            "id": instance.id,
            "phone": instance.username,
            "first_name": instance.first_name,
            "last_name": instance.last_name,
        }


class PhoneTokenObtainPairSerializer(TokenObtainPairSerializer):
    phone = serializers.CharField(write_only=True)
    username_field = "phone"

    def validate(self, attrs):
        phone = attrs.get("phone", "").strip()
        password = attrs.get("password")
        user = authenticate(
            request=self.context.get("request"),
            username=phone,
            password=password,
        )
        if user is None:
            raise serializers.ValidationError("Неверный номер телефона или пароль.")
        if not user.is_active:
            raise serializers.ValidationError("Пользователь отключен.")

        refresh = RefreshToken.for_user(user)
        return {
            "refresh": str(refresh),
            "access": str(refresh.access_token),
            "user": {
                "id": user.id,
                "phone": user.username,
                "first_name": user.first_name,
                "last_name": user.last_name,
                "is_staff": user.is_staff,
            },
        }
