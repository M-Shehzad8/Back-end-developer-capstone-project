from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Book


class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ['id', 'customer', 'table_number', 'total_amount', 'created_at']


class CreateBookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ['table_number', 'total_amount']
