from django.contrib import admin
from .models import Student

# Register your models here.
admin.site.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'age', 'email', 'address')
    search_fields = ('name', 'email')
    list_filter = ('age',)

