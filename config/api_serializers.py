from rest_framework import serializers


class APIErrorSerializer(serializers.Serializer):
    code = serializers.CharField()
    detail = serializers.CharField()


class APIValidationErrorSerializer(APIErrorSerializer):
    errors = serializers.JSONField()


class APIBadRequestSerializer(APIErrorSerializer):
    errors = serializers.JSONField(required=False)
