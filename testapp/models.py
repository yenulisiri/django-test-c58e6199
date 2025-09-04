from django.db import models
from django.core.validators import MinValueValidator
from django.contrib.auth.models import User

class Calculation(models.Model):
    """
    Represents a calculation performed by the calculator.
    Stores the input numbers and the result.
    """
    input1 = models.DecimalField(max_digits=20, decimal_places=10, validators=[MinValueValidator(0)], default=0)
    input2 = models.DecimalField(max_digits=20, decimal_places=10, validators=[MinValueValidator(0)], default=0)
    operation = models.CharField(max_length=10, choices=[
        ('add', 'Addition'),
        ('subtract', 'Subtraction'),
        ('multiply', 'Multiplication'),
        ('divide', 'Division')
    ])
    result = models.DecimalField(max_digits=20, decimal_places=10, blank=True, null=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.input1} {self.operation} {self.input2} = {self.result}"