from django.db import models
from django.utils import timezone
from django.core.validators import RegexValidator


class GalleryItem(models.Model):
    def image_upload_path(instance,filename):
        now = timezone.now()
        return f"images/gallery/{now.year:04}{now.month:02}{now.day:02}{now.second:02}_{filename}"
    
    categories = (
        ("ceremony","مراسم مدرسه"),
        ("trip","اردو های دانش آموزی"),
        ("lab","فعالیت های آزمایشگاهی"),
        ("library","کتابخانه و امکانات"),
    )
    title = models.CharField(max_length=110,verbose_name="موضوع")
    description = models.TextField(blank=True,verbose_name="توضیحات")
    icon = models.CharField(max_length=50,verbose_name="آیکن",help_text="یک ایموجی به عنوان تصویر جایگزین بگذارید")
    category = models.CharField(max_length=100,choices=categories,verbose_name="دسته بندی")

    date = models.DateTimeField(verbose_name="تاریخ عکس")
    
    image = models.ImageField(verbose_name="تصویر",upload_to=image_upload_path)

    class Meta:
        verbose_name = "تصویر گالری"
        verbose_name_plural = "تصاویر گالری"

    def __str__(self):
        return self.title

class SchoolAchievements(models.Model):
    def image_upload_path(instance,filename):
        now = timezone.now()
        return f"images/achievements/{now.year:04}{now.month:02}{now.day:02}{now.second:02}_{filename}"

    categories = (
        ("academic","برترین های علمی"),
        ("sports","افتخارات ورزشی"),
        ("art","آثار برتر هنری"),
        ("creative","پروژه های خلاقانه"),
    )
    title = models.CharField(max_length=110,verbose_name="موضوع")
    description = models.TextField(blank=True,verbose_name="توضیحات")
    summary = models.TextField(blank=True,verbose_name="خلاصه",max_length=500)
    icon = models.CharField(max_length=50,verbose_name="آیکن",help_text="یک ایموجی به عنوان تصویر جایگزین بگذارید")
    category = models.CharField(max_length=100,choices=categories,verbose_name="دسته بندی")
    

    date = models.DateField(verbose_name="تاریخ عکس")
    
    image = models.ImageField(verbose_name="تصویر",upload_to=image_upload_path)

    class Meta:
        verbose_name = "افتخار دانش آموزان"
        verbose_name_plural = "افتخارات دانش آموزان"

    def __str__(self):
        return self.title

class Ticket(models.Model):
    
    message_types = (
        ("suggestion","پیشنهاد"),
        ("criticism","انتقاد"),
        ("complaint","شکایت"),
        ("request_to_contact_management","درخواست ارتباط با مدیریت"),
    )
    
    full_name = models.CharField(verbose_name="نام و نام خانوادگی",max_length=110)
    phone_number = models.CharField(
        verbose_name="شماره تلفن",
        max_length=110,
        validators=[RegexValidator(r"^(?:(?:\+?98)|0)?9\d{2}[-\s]?\d{3}[-\s]?\d{4}$"),],
            )
    message_type= models.CharField(choices=message_types,max_length=110,verbose_name="نوع پیام")

    message = models.TextField(verbose_name="پیام",max_length=1024)

    def __str__(self):
        return f"{self.full_name}-{self.phone_number}-{self.get_message_type_display()}-{self.message[:60]}..."

    class Meta:
        verbose_name = 'تیکت'
        verbose_name_plural = 'تیکت ها'