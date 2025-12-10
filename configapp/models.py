from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin 
from django.utils import timezone
from datetime import timedelta
from django.core.validators import RegexValidator

# Create your models here.

class BaseModel(models.Model):
    created_ed = models.DateField(auto_now_add=True)
    updated_ed = models.DateField(auto_now=True)

    class Meta:
        abstract = True

class Departments(BaseModel):
    title = models.CharField(max_length=50)
    is_active = models.BooleanField(default=True)
    descriptions = models.CharField(max_length=500 , null= True , blank=True)

    def __str__(self):
        return self.title

class Coures(BaseModel):
    title = models.CharField(max_length=50)
    descriptions = models.CharField(max_length=500 , blank=True , null= True )
    
    def __str__(self):
        return self.title
    

class CustomUserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("Email kiritilishi shart!")

        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_admin', True)
        extra_fields.setdefault('is_staff', True)

        return self.create_user(email, password, **extra_fields)      

class User(AbstractBaseUser, PermissionsMixin):
    phone_regex = RegexValidator(
        regex=r'^\+998\d{9}$',
        message="+998XXXXXXXXX formatida kiriting."
    )

    username = models.CharField(max_length=50, unique=True)
    email = models.EmailField(unique=True, null=True, blank=True)

    is_admin = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    is_student = models.BooleanField(default=False)
    is_teacher = models.BooleanField(default=False)

    phone = models.CharField(
        validators=[phone_regex],
        max_length=15,
        unique=True,
        null=True,
        blank=True
    )

    objects = CustomUserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    def __str__(self):
        return self.email

    @property
    def is_superuser(self):
        return self.is_admin

    
class Techer(BaseModel):
    user = models.OneToOneField(User , on_delete=models.CASCADE , related_name='user')
    departmenst = models.ManyToManyField(Departments , related_name='get_department')
    coures = models.ManyToManyField(Coures , related_name='get_coures')
    descriptions = models.CharField(max_length=500 , blank=True , null=True)

    def __str__(self):
        return self.user.email
    

class Student(BaseModel):
    user = models.OneToOneField(User , on_delete=models.CASCADE)
    is_line = models.BooleanField(default=False)
    descriptions = models.CharField(max_length=500 , blank=True , null=True)

    def __str__(self):
        return self.user.email
    

