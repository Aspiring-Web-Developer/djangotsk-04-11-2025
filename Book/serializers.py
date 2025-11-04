from rest_framework import serializers
from .models import *

class Book_serializers(serializers.ModelSerializer):
    class Meta:
        model=Book_Models
        fields="__all__"