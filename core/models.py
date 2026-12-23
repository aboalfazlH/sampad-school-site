from django.db import models


class GalleryItem(models.Model):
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
    
    image = models.ImageField(verbose_name="تصویر",)

    class Meta:
        verbose_name = "تصویر گالری"
        verbose_name_plural = "تصاویر گالری"

    def __str__(self):
        return self.title