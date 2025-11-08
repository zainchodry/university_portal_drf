from rest_framework import serializers
from django.contrib.auth import get_user_model, password_validation

User = get_user_model()


class RegisterSerializer(serializers.ModelSerializer):
    ROLE_CHOICES = [
        ('student', 'Student'),
        ('staff', 'Staff'),
        ('professor', 'Professor'),
        ('admin', 'Admin'),
    ]

    password = serializers.CharField(write_only=True, required=True)
    confirm_password = serializers.CharField(write_only=True, required=True)
    role = serializers.ChoiceField(choices=ROLE_CHOICES, required=True)

    class Meta:
        model = User
        fields = ['firstname', 'lastname', 'email', 'role', 'password', 'confirm_password']

    def validate(self, attrs):
        email = attrs.get('email')
        password = attrs.get('password')
        confirm_password = attrs.get('confirm_password')

        if User.objects.filter(email=email).exists():
            raise serializers.ValidationError({"email": "This email is already registered."})

        if password != confirm_password:
            raise serializers.ValidationError({"password": "Passwords do not match."})

        if not email.endswith("@gmail.com"):
            raise serializers.ValidationError({"email": "Email must end with @gmail.com"})

        password_validation.validate_password(password)

        return attrs

    def create(self, validated_data):
        validated_data.pop('confirm_password')
        password = validated_data.pop('password')
        user = User.objects.create_user(password=password, **validated_data)
        return user


class ChangePasswordSerializer(serializers.Serializer):
    old_password = serializers.CharField(write_only=True, required=True)
    new_password = serializers.CharField(write_only=True, required=True)

    def validate_new_password(self, value):
        password_validation.validate_password(value)
        return value


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['firstname', 'lastname', 'email', 'role', 'is_active', 'is_staff']

