from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Calculation

class CalculationSerializer(serializers.ModelSerializer):
    """
    Serializer for the Calculation model.
    """
    class Meta:
        model = Calculation
        fields = ['id', 'input1', 'input2', 'operation', 'result']
        read_only_fields = ['result']

    def validate(self, data):
        """
        Custom validation to prevent division by zero.
        """
        if data['operation'] == 'divide' and data['input2'] == 0:
            raise serializers.ValidationError("Division by zero is not allowed.")
        return data

    def create(self, validated_data):
        """
        Override create method to perform the calculation and save the result.
        """
        input1 = validated_data['input1']
        input2 = validated_data['input2']
        operation = validated_data['operation']

        try:
            if operation == 'add':
                result = input1 + input2
            elif operation == 'subtract':
                result = input1 - input2
            elif operation == 'multiply':
                result = input1 * input2
            elif operation == 'divide':
                result = input1 / input2
            else:
                raise serializers.ValidationError("Invalid operation.")

            validated_data['result'] = result
            return Calculation.objects.create(**validated_data)

        except Exception as e:
            raise serializers.ValidationError(str(e))