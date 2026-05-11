from django.db import models

# Create your models here.
class Genders(models.Model):
    class Meta:
        db_table = 'tbl_genders'

    gender_id = models.BigAutoField(primary_key=True, blank=False, null=False) #gender_id BIGINT NOT NULL AUTO_INCREMENT PRIMARY KEY
    gender = models.CharField(max_length=55, blank=False,) #gender VARCHAR(55) NOT NULL
    created_at = models.DateTimeField(auto_now_add=True) #created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    updated_at = models.DateTimeField(auto_now=True) #updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP

class Users(models.Model):
    class Meta:
        db_table = 'tbl_users'

    user_id = models.BigAutoField(primary_key=True, blank=False, null=False) #user_id BIGINT NOT NULL AUTO_INCREMENT PRIMARY KEY
    full_name = models.CharField(max_length=55, blank=False,) #full_name VARCHAR(55) NOT NULL
    gender = models.ForeignKey(Genders, on_delete=models.SET_NULL, null=True, blank=True)
    birth_date = models.DateField(blank=False,) #birth_date DATE NOT NULL
    address = models.CharField(max_length=255, blank=False,) #address VARCHAR(255) NOT NULL
    contact_number = models.CharField(max_length=55, blank=False,) #contact_number VARCHAR(55) NOT NULL 
    email = models.EmailField(max_length=55, blank=True,) #email VARCHAR(55) DEFAULT NULL
    username = models.CharField(max_length=55, blank=False, unique=True) #username VARCHAR(55) NOT NULL UNIQUE
    password = models.CharField(max_length=255, blank=False,) #password VARCHAR(255) NOT NULL
    profile_pic = models.ImageField(upload_to='profile_pics/', null=True, blank=True, default=None)
    created_at = models.DateTimeField(auto_now_add=True) #created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    updated_at = models.DateTimeField(auto_now=True) #updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP

    class Meta:
        db_table = 'tbl_users'
 
    def __str__(self):
        return f"{self.firstname} {self.lastname}"

