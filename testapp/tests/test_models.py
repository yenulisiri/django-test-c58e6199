from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
    
    def test_model_creation(self):
        calculation = Calculation.objects.create(input1=5, input2=3, operation='add', result=8)
        self.assertEqual(calculation.input1, 5)
        self.assertEqual(calculation.input2, 3)
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.result, 8)

    def test_model_validation(self):
        with self.assertRaises(ValidationError):
            Calculation.objects.create(input1=-1, input2=3, operation='add') # Invalid input1
        
        with self.assertRaises(ValidationError):
            Calculation.objects.create(input1=5, input2=-1, operation='add') # Invalid input2

        calculation = Calculation(input1=-1, input2=3, operation='add') # Invalid input1
        with self.assertRaises(ValidationError):
            calculation.full_clean()  # Call full_clean to trigger validators

    def test_model_methods(self):
        calculation = Calculation.objects.create(input1=5, input2=3, operation='add', result=8)
        self.assertEqual(str(calculation), "5.0000000000 add 3.0000000000 = 8.0000000000")