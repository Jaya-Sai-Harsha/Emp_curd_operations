from django.contrib import admin
from api.models import Employees
class Employee_Admin(admin.ModelAdmin):
    list_display=['id','First_name','Last_name','Company','Email']
admin.site.register(Employees,Employee_Admin)
