from django.core.validators import FileExtensionValidator
from django.db import models
from django.contrib.auth.models import AbstractUser



ORDINARY_USER,MANAGER,ADMIN=('Ordinary_user','manager','admin')
NEW, CODE_VERIFIED,DONE,PHOTO_DONE,=('new','code','done','photo')
VIA_EMAIL,VIA_PHONE=('via_email','via_phone')





class User(AbstractUser):
    USER_ROLE=(
    (ORDINARY_USER,'Ordinary_user'),
    (ORDINARY_USER,'Manager'),
    (ORDINARY_USER,'Admin'),
    )

    AUTH_STATUS=(
        (NEW ,NEW),
        (CODE_VERIFIED,CODE_VERIFIED),
        (DONE,DONE),
        (PHOTO_DONE,PHOTO_DONE),
    )
    AUTH_TYPE=(
    (VIA_EMAIL,VIA_EMAIL),
    (VIA_PHONE,VIA_PHONE),
    )

    user_role = models.CharField(max_length=29,choices=USER_ROLE,default=ORDINARY_USER)
    auth_status=models.CharField(max_length=29,choices=AUTH_STATUS,default=NEW)
    auth_type = models.CharField(max_length=29,choices=AUTH_TYPE,default=)
    email = models.EmailField(unique=True,null=True,blank=True)
    phone_number = models.CharField(max_length=13,unique=True, null=True,blank=True)
    photo = models.ImageField(upload_to='users_photos/',null=True,blank=True,\

            validators=[FileExtensionValidator(allowed_extensions=['jpg','jpeg','png','.heci'])])



