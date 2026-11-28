from rest_framework import serializers

class ContactSerializer(serializers.Serializer):
    name = serializers.CharField(min_length=2, max_length=80)
    email = serializers.EmailField(max_length=254)
    subject = serializers.CharField(min_length=3, max_length=120)
    message = serializers.CharField(min_length=10, max_length=5000)

class NewsletterSerializer(serializers.Serializer):
    email = serializers.EmailField(max_length=254)
