from rest_framework import serializers

class CSModelSerializer(serializers.ModelSerializer):

    class Meta:
        abstract = True
