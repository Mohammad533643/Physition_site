from django.db import models
from django.core.validators import MinLengthValidator
from django.contrib.auth import get_user_model
# Create your models here.

User = get_user_model()


class Doctors(models.Model):
    Full_name = models.CharField(max_length=200, verbose_name="نام پزشک")
    Physition_id = models.CharField(validators=[MinLengthValidator(
        6)], max_length=6, null=True, verbose_name="کد پزشک")
    Specialty = models.CharField(max_length=50, verbose_name="تخصص")
    Work_experience = models.CharField(max_length=20, verbose_name="سابقه")
    Addres = models.CharField(max_length=200, verbose_name="آدرس")
    Consultation_fee = models.CharField(
        max_length=7, null=True, blank=True, verbose_name="هزینه ویزیت")
    Phone_number = models.CharField(
        validators=[MinLengthValidator(11)], max_length=11, verbose_name="شماره تماس")
    user = models.ForeignKey(User, on_delete=models.CASCADE,
                             related_name="Doctor", verbose_name="نویسنده")
    Img = models.ImageField(upload_to="doctors/profile_pic/",
                            blank=True,
                            null=True,
                            verbose_name="عکس پروفایل")
    Description = models.TextField(
        max_length=1000, null=True, blank=True, verbose_name="توضیحات بیشتر(اختیاری)")

    def __str__(self):
        return self.Full_name

    class Meta:
        db_table = "Doctors_information"
        verbose_name = "اطلاعات پزشکان"
        verbose_name_plural = "اطلاعات پزشکان"
