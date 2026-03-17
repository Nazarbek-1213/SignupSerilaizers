from secrets import token_hex
from tokenize import Token

from django.contrib.auth.password_validation import password_changed
from django.template.defaultfilters import upper


from django.db.models.fields import return_None
from rest_framework import serializers,status
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response
from .utility import  *

from configapp.models import CustomUser


class SignUpSerializers(serializers.Serializer):
    class Meta:
        model=CustomUser
        fields= ['first_name','username','phone_number','address','password']

    def validate(self, data):
        data =self.auth_validate(data)
        password=data.get('password',None)
        if password is None:
            raise ValidationError({'succes':False, 'xabar':'messege should be qwritten'})
        
        return data
    
    def username_validate(self,data):
        username=data.get('username',None)
        if username is None:
            raise ValidationError({'succes':False, 'xabar':'messege should be qwritten'})
        return data

    @staticmethod
    def auth_validate(data):
        phone_number=data.get('phone_number',None)
        if phone_number is None:
            data={
                'status':status.HTTP_400_BAD_REQUEST,
                'messege':'tel raqamni kiritmagansiz'
            }
            raise ValidationError(data)
        regex_func(phone_number)
        return data

    def create(self, validated_data):
        user=CustomUser.objects.create_user(**validated_data)
        token, _= Token.objects.get_or_create(user=user)
        data={
            'status':status.HTTP_200_OK,
            'username':user.username,
            'token':token.key
        }
        return data

    