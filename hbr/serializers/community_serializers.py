from rest_framework import serializers
from hbr.models import Community

class CommunitySerializer(serializers.ModelSerializer):
    class Meta:
        model = Community
        fields = ['id', 'name', 'active', 'owner', 'members']
        read_only_fields = ['id', 'owner'] 

