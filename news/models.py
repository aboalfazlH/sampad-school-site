from django.db import models
from django.utils import timezone


class News(models.Model):
    """News model for Control News"""
    def thumbnail_upload_path(instance,filename):
        now = timezone.now()
        return f"images/news/thumbnails/{now.year:04}{now.month:02}{now.day:02}/{now.second:02}/{filename}"
        
    title = models.CharField(verbose_name="موضوع",max_length=110)
    description = models.TextField(verbose_name="توضیحات",blank=True,null=True)
    
    thumbnail = models.ImageField(verbose_name="تصویر اصلی",upload_to=thumbnail_upload_path,default="images/defaults/image-404.png")

    author = models.ForeignKey("users.User",on_delete=models.CASCADE,verbose_name="نویسنده")

    write_at = models.DateTimeField(auto_now_add=True,verbose_name="تاریخ نوشته شدن")
    update_at = models.DateTimeField(auto_now=True,verbose_name="تاریخ به روز شدن")

    class Meta:
        verbose_name = "خبر"
        verbose_name_plural = "اخبار"

    def __str__(self):
        return self.title