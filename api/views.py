from django.shortcuts import render
from api.models import Employees
from api.serializers import Employee_Serializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
class Emp_details(APIView):
    def get(self,request):
        employees=Employees.objects.all()
        serializer=Employee_Serializer(employees,many=True)
        return Response(serializer.data)
    def post(self,request):
        serializer=Employee_Serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response("Not Found")
class Emp_details_1(APIView):
    def get_object(self,pk):
        try:
            return Employees.objects.get(pk=pk)
        except Employees.DoesNotExist:
            return Response("Not Found")
    def get(self,request,pk):
        employees=self.get_object(pk)
        serializer=Employee_Serializer(employees)
        return Response(serializer.data)
    def put(self,request,pk):
        employees=self.get_object(pk)
        serializer=Employee_Serializer(employees,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
    def delete(self,request,pk):
        employees=self.get_object(pk)
        employees.delete()
        return Response("One record is deleted sucessfully",status=404)
