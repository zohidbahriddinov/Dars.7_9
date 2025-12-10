from django.contrib import admin
from .models import User, Techer, Student, Departments, Coures

admin.site.register(User)
admin.site.register(Techer)
admin.site.register(Student)
admin.site.register(Departments)
admin.site.register(Coures)