from rest_framework import serializers
from hbr.models import User

class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    
    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'name',
            'email',
            'telephone',
            'password'
        ]


    def validate_telephone(self, value):
        if value:
            telephone = ''.join(
                character for character in value
                if character.isdigit()
            )

            if len(telephone) not in (10, 11):
                raise serializers.ValidationError(
                    'O telefone deve possuir 10 ou 11 dígitos.'
                )


            if not telephone.isdigit() or len(telephone) != len(value.replace(' ', '').replace('-', '').replace('(', '').replace(')', '')):
                raise serializers.ValidationError(
                    'O telefone possui caracteres inválidos.'
                )

        return value


    def create(self, validated_data):
        password = validated_data.pop('password')

        user = User(**validated_data)
        user.set_password(password)
        user.save()

        return user
    

    def update(self, instance, validated_data):
        password = validated_data.pop('password', None)

        for attribute, value in validated_data.items():
            setattr(instance, attribute, value)

        if password:
            instance.set_password(password)

        instance.save()

        return instance

