from django.contrib.auth import authenticate
from rest_framework.serializers import ModelSerializer,Serializer, ValidationError, CharField
from .models import *
class RegisterSerializers(ModelSerializer):
    class Meta:
        model = User
        fields= ['username','first_name','last_name','phone_number','password']
    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user

class LoginSerializer(Serializer):
    username = CharField()
    password=CharField()
    def validate(self, attrs):
        user = authenticate(username=attrs['username'],password=attrs['password'])
        if not user:
            raise ValidationError("Username or password i wrong")
        attrs['user']=user
        return attrs