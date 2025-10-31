from rest_framework.serializers import ModelSerializer
from api.models import Employees
class Employee_Serializer(ModelSerializer):
    class Meta:
        model=Employees
        fields="__all__"