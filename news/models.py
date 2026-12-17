from django.db import models
from django.utils import timezone


class News(models.Model):
    """News model for Control News"""
    def thumbnail_upload_path(instance,filename):
        now = timezone.now()
        return f"images/news/thumbnails/{now.year:04}{now.month:02}{now.day:02}{now.second:02}/{filename}"
        
    title = models.CharField(verbose_name="موضوع",max_length=110)
    description = models.TextField(verbose_name="توضیحات",blank=True,null=True)
    
    thumbnail = models.ImageField(verbose_name="تصویر اصلی",upload_to=thumbnail_upload_path,default="images/defaults/image-404.png")

    author = models.ForeignKey("users.User",on_delete=models.CASCADE,verbose_name="نویسنده")

    write_at = models.DateTimeField(auto_now_add=True,verbose_name="تاریخ نوشته شدن")
    update_at = models.DateTimeField(auto_now=True,verbose_name="تاریخ به روز شدن")

    is_active = models.BooleanField(verbose_name="فعال",default=True)
    is_verify = models.BooleanField(verbose_name="تایید شده",default=False)
    
    class Meta:
        verbose_name = "خبر"
        verbose_name_plural = "اخبار"

    def __str__(self):
        return self.title

class Announcements(models.Model):
    """Announcements model for Send Announcements"""

    def thumbnail_upload_path(instance,filename):
            now = timezone.now()
            return f"images/announcements/thumbnails/{now.year:04}{now.month:02}{now.day:02}{now.second:02}/{filename}"
            
    title = models.CharField(verbose_name="موضوع",max_length=110)
    description = models.TextField(verbose_name="توضیحات",blank=True,null=True)
    
    thumbnail = models.ImageField(verbose_name="تصویر اصلی",upload_to=thumbnail_upload_path,default="images/defaults/image-404.png")

    author = models.ForeignKey("users.User",on_delete=models.CASCADE,verbose_name="نویسنده")

    write_at = models.DateTimeField(auto_now_add=True,verbose_name="تاریخ نوشته شدن")
    update_at = models.DateTimeField(auto_now=True,verbose_name="تاریخ به روز شدن")

    is_active = models.BooleanField(verbose_name="فعال",default=True)
    is_verify = models.BooleanField(verbose_name="تایید شده",default=False)

    class Meta:
        verbose_name = "اطلاعیه"
        verbose_name_plural = "اطلاعیه ها"

    def __str__(self):
        return self.title
