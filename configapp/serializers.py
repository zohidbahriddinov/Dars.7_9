from .models import *
from rest_framework import serializers
from rest_framework.serializers import ModelSerializer
from django.contrib.auth import authenticate

class UserSerializers(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['username' , 'email' , 'password' , 'phone']
        read_only_fields = ['is_admin' , 'is_staff' , 'is_active']

    

# class SendEmail(serializers.Serializer):
#     text = serializers.CharField()
#     email = serializers.EmailField()


class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Departments
        fields = ['id', 'title', 'descriptions', 'is_active', 'created_ed', 'updated_ed']


class CouresSerializer(serializers.ModelSerializer):
    class Meta:
        model = Coures
        fields = ['id', 'title', 'descriptions', 'created_ed', 'updated_ed']


class TecherSerializer(serializers.ModelSerializer):
    user = UserSerializers()  

    class Meta:
        model = Techer
        fields = '__all__'

    def create(self, validated_data):
        user_data = validated_data.pop('user')
        departmenst_data = validated_data.pop('departmenst', [])
        coures_data = validated_data.pop('coures', [])

       
        user = User.objects.create_user(**user_data)

        techer = Techer.objects.create(user=user, **validated_data)

        techer.departmenst.set(departmenst_data)
        techer.coures.set(coures_data)

        return techer



class StudentSerializer(serializers.ModelSerializer):
    user = UserSerializers()

    class Meta:
        model = Student
        fields = ['user',  'is_line', 'descriptions']

    def create(self, validated_data):
        user_data = validated_data.pop('user')
      
        user = User.objects.create(**user_data)
      
        student = Student.objects.create(
            user=user,
            is_line=validated_data.get("is_line", False),
            descriptions=validated_data.get("descriptions", "")
        )


        return student
