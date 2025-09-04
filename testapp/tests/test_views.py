from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculate_url = reverse('calculate')
        self.calculation_list_url = reverse('calculation-list')


    def test_get_endpoint(self):

        Calculation.objects.create(input1=5, input2=3, operation='add', result=8)

        response = self.client.get(self.calculation_list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['input1'], '5.0000000000') # Check DecimalField value
        self.assertEqual(response.data[0]['input2'], '3.0000000000')
        self.assertEqual(response.data[0]['operation'], 'add')

    def test_post_endpoint_success(self):
        data = {'input1': 5, 'input2': 3, 'operation': 'add'}
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.input1, 5)
        self.assertEqual(calculation.input2, 3)
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.result, 8) # Ensure result is calculated and saved.
        self.assertEqual(float(response.data['result']), 8.0)  # Check result in the response

    def test_post_endpoint_division_by_zero(self):
        data = {'input1': 5, 'input2': 0, 'operation': 'divide'}
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('non_field_errors', response.data)
        self.assertEqual(response.data['non_field_errors'][0], "Division by zero is not allowed.")

    def test_post_endpoint_invalid_operation(self):
        data = {'input1': 5, 'input2': 3, 'operation': 'invalid'}
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('non_field_errors', response.data)

    def test_calculation_detail_get(self):
        calculation = Calculation.objects.create(input1=10, input2=2, operation='divide', result=5)
        url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(float(response.data['input1']), 10.0)
        self.assertEqual(float(response.data['input2']), 2.0)
        self.assertEqual(response.data['operation'], 'divide')
        self.assertEqual(float(response.data['result']), 5.0)

    def test_calculation_detail_not_found(self):
        url = reverse('calculation-detail', kwargs={'pk': 999})  # Non-existent PK
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_calculation_detail_put(self):
        calculation = Calculation.objects.create(input1=10, input2=2, operation='divide', result=5)
        url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        updated_data = {'input1': 20, 'input2': 4, 'operation': 'divide'}  # Result is not editable

        response = self.client.put(url, updated_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        updated_calculation = Calculation.objects.get(pk=calculation.pk)
        self.assertEqual(updated_calculation.input1, 20)
        self.assertEqual(updated_calculation.input2, 4)
        self.assertEqual(updated_calculation.operation, 'divide')
        self.assertEqual(updated_calculation.result, 5.0)  # Make sure original result kept on the PUT request, since it is read only.

    def test_calculation_detail_delete(self):
        calculation = Calculation.objects.create(input1=10, input2=2, operation='divide', result=5)
        url = reverse('calculation-detail', kwargs={'pk': calculation.pk})

        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Calculation.objects.count(), 0)  # Ensure it's deleted.