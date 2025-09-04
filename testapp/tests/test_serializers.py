from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        
    def test_serializer_valid_data(self):
        data = {'input1': 5, 'input2': 3, 'operation': 'add'}
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        validated_data = serializer.validated_data
        self.assertEqual(validated_data['input1'], 5)
        self.assertEqual(validated_data['input2'], 3)
        self.assertEqual(validated_data['operation'], 'add')

        calculation = serializer.create(validated_data)
        self.assertEqual(calculation.result, 8)


    def test_serializer_invalid_data(self):
        data = {'input1': 5, 'input2': 0, 'operation': 'divide'}
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors)
        self.assertEqual(serializer.errors['non_field_errors'][0], "Division by zero is not allowed.")

        data = {'input1': 5, 'input2': 3, 'operation': 'invalid'}
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors)