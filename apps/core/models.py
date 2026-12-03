from django.db import models
from django.utils.text import slugify

class HeroSection(models.Model):
    name = models.CharField(max_length=100, verbose_name='نام و نام خانوادگی')
    job_title = models.CharField(max_length=200, verbose_name='عنوان شغل')
    button_text = models.CharField(max_length=100, verbose_name='متن دکمه')
    resume_file = models.FileField(upload_to='hero/resume/', verbose_name='رزومه', blank=True, null=True)
    avatar = models.ImageField(upload_to='hero/', verbose_name='تصویر آواتار')
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name='اطلاعات شخصی'
        verbose_name_plural='اطلاعات شخصی'
        

class About(models.Model):
    quote = models.CharField(max_length=100, verbose_name='نقل قول')
    description = models.TextField(verbose_name='توضیحات درباره من')
    job_title = models.CharField(max_length=200, verbose_name='عنوان شغل')
    name = models.CharField(max_length=100, verbose_name='نام و نام خانوادگی')
    signature = models.ImageField(upload_to='about/', verbose_name='امضای دیجیتال')
    main_image = models.ImageField(upload_to='about/', verbose_name='عکس اصلی درباره من')
    
    def __str__(self):
        return self.name

    class Meta:
        verbose_name='درباره من'
        verbose_name_plural='درباره من'
        
'''
on_delete توضیحات 
حذف شود چه اتفاقی برای سوشیال لینک های آن رخ دهد about هنگامی که رکوردی از
به شکل خودکار حذف میشود n تمام رکورد های متناظر آن در جول سمت  aboutبا حذف هر رکورد cascade حالت
'''
# About مدل شبکه های اجتماعی مربوط به مدل 
class SocialLink(models.Model):
    about = models.ForeignKey(
    About, # وصل میشود about مدل مقصد به عبارتی دیگر هرشبکه اجتماعی به یک 
    on_delete= models.CASCADE,
    related_name= 'social_links', # میباشد About برای دسترسی معکوس استفاده میشود یعنی یک نام از سمت 
    verbose_name='درباره'
    )
    name = models.CharField(max_length=50, verbose_name='نام شبکه اجتماعی')
    icon = models.ImageField(upload_to='about/social/', verbose_name='آیکون شبکه اجتماعی')
    url = models.URLField(verbose_name='لینک شبکه اجتماعی')
    order = models.PositiveIntegerField(default=0, verbose_name='تزتیب نمایش')
    
    def __str__(self):
        return self.name

    class Meta:
        verbose_name='شبکه اجتماعی'
        verbose_name_plural='شبکه های اجتماعی'
        ordering=['order']
        

# About مدل مهارت ها مربوط به مدل 
class Skill(models.Model):
    about = models.ForeignKey(
        About, # وصل میشود about مدل مقصد به عبارتی دیگر هرشبکه اجتماعی به یک 
        on_delete= models.CASCADE,
        related_name= 'skills', # میباشد About برای دسترسی معکوس استفاده میشود یعنی یک نام از سمت 
        verbose_name='درباره'
        )
    title = models.CharField(max_length=100, verbose_name='عنوان مهارت')
    description = models.TextField(verbose_name='توضیحات')
    percentage = models.PositiveIntegerField(verbose_name='درصد تسلط')
    bg_color = models.CharField(max_length=30, verbose_name='رنگ پس زمینه')
    
    def __str__(self):
        return self.title

    class Meta:
        verbose_name='مهارت'
        verbose_name_plural='مهارت ها'
        
# Skill آیکون های مربوط به هر مهارت مربوط به مدل 
class SkillIcon(models.Model):
    skill = models.ForeignKey(
        Skill,
        on_delete= models.CASCADE,
        related_name='icons',
        verbose_name='توانایی'
    )
    icon_image = models.ImageField(upload_to='about/skill_icons/', verbose_name='تصویر آیکون')
    url = models.URLField(blank=True, null=True, verbose_name='لینک(اختیاری)')
    
    def __str__(self):
        return f'آیکون  {self.skill.title}'

    class Meta:
        verbose_name='آیکون مهارت'
        verbose_name_plural='آیکون مهارت ها'
        
        
class WorkExperience(models.Model):
    position = models.CharField(max_length=100, verbose_name='جایگاه شغلی')
    company = models.CharField(max_length=100, verbose_name='کمپانی')
    start_year = models.IntegerField(verbose_name='سال شروع همکاری')
    # end_year به‌صورت رشته است تا مقدار «الان» هم قابل ذخیره باشد
    end_year = models.CharField(max_length=10, blank=True, null=True, verbose_name='سال پایان همکاری/الان')
    description = models.TextField(verbose_name='توضیحات')

    def __str__(self):
        return f'{self.position} در {self.company}'

    class Meta:
        verbose_name = 'سابقه کاری'
        verbose_name_plural = "سوابق کاری"
        ordering = ['start_year']
        

# ============================================================
# EducationExperience - سوابق تحصیلی
# ============================================================
class EducationExperience(models.Model):
    degree = models.CharField(max_length=100, verbose_name='مدرک تحصیلی')
    university = models.CharField(max_length=100, verbose_name='نام دانشگاه')
    start_year = models.IntegerField(verbose_name='سال شروع تحصیل')
    end_year = models.IntegerField(verbose_name='سال پایان تحصیل')
    description = models.TextField(verbose_name='توضیحات')

    def __str__(self):
        return f'{self.degree} در {self.university}'

    class Meta:
        verbose_name = 'سابقه تحصیلی'
        verbose_name_plural = "سوابق تحصیلی"
        ordering = ['start_year']
        
        
# مدل سرویس ها
class ServicesSection(models.Model):
    title = models.CharField(max_length=100, verbose_name='عنوان توانایی')
    description = models.TextField(verbose_name='توضیحات')
    # کد SVG برای آیکون خدمت (به‌صورت متن ذخیره می‌شود)
    svg_code = models.TextField(verbose_name='SVG کد')
    bg_color = models.CharField(max_length=20, default='#84a59d', blank=True, null=True, verbose_name='رنگ پس زمینه')

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'توانایی'
        verbose_name_plural = "توانایی‌ها"
        
        
        
        

# ============================================================
# PortfolioCategory - دسته‌بندی پروژه‌ها (برای فیلتر کردن)
# ============================================================

class PortfolioCategory(models.Model):
    name = models.CharField(max_length=50, unique=True, verbose_name="نام دسته‌بندی")
    # slug برای استفاده در فیلتر جاوااسکریپت (mixitup)
    slug = models.SlugField(max_length=50, unique=True, blank=True, verbose_name="اسلاگ (برای فیلتر)")

    def save(self, *args, **kwargs):
        # تولید خودکار slug از روی name اگر خالی باشد
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "دسته‌بندی"
        verbose_name_plural = "دسته‌بندی‌ها"


# ============================================================
# PortfolioItem - آیتم‌های نمونه کار
# ============================================================

class PortfolioItem(models.Model):
    title = models.CharField(max_length=255, verbose_name='عنوان')
    description = models.TextField(blank=True, null=True, verbose_name='توضیحات')

    # رابطه چندبه‌چند با دسته‌بندی‌ها
    categories = models.ManyToManyField(PortfolioCategory, related_name='portfolio_items', verbose_name='دسته‌بندی‌ها')

    thumbnail_picture = models.ImageField(upload_to='portfolio/thumbnail/', verbose_name='تصویر بندانگشتی')
    main_picture = models.ImageField(upload_to='portfolio/main/', verbose_name='تصویر اصلی')
    # لینک اختیاری به پروژه خارجی
    link = models.URLField(blank=True, null=True, verbose_name='لینک نمونه کار')

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'نمونه کار'
        verbose_name_plural = 'نمونه کارها'



# FreelanceRequest - درخواست‌های فریلنسری از فرم مودال

class FreelanceRequest(models.Model):
    # گزینه‌های نوع نرخ
    RATE_CHOICES = [
        ('fixed', 'نرخ ثابت'),
        ('hourly', 'نرخ ساعتی'),
    ]

    name = models.CharField(max_length=100, verbose_name='نام')
    email = models.EmailField(verbose_name='ایمیل')
    rate_type = models.CharField(max_length=10, choices=RATE_CHOICES, default='fixed', verbose_name='نوع نرخ')
    special_offer = models.CharField(max_length=255, blank=True, null=True, verbose_name='پیشنهاد ویژه')
    proposal = models.TextField(verbose_name='متن پیشنهاد')
    # تاریخ ثبت به‌صورت خودکار
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ ثبت')

    def __str__(self):
        return f"{self.name} - {self.email}"

    class Meta:
        verbose_name = "درخواست فریلنسری"
        verbose_name_plural = "درخواست‌های فریلنسری"
        ordering = ["-created_at"]


# JobRequest - درخواست‌های شغلی از فرم مودال

class JobRequest(models.Model):
    # گزینه‌های نوع شغل
    JOB_TYPE_CHOICES = [
        ('remote', 'شغل مجازی'),
        ('office', 'شغل اداری'),
    ]

    name = models.CharField(max_length=100, verbose_name='نام')
    email = models.EmailField(verbose_name='ایمیل')
    job_type = models.CharField(max_length=10, choices=JOB_TYPE_CHOICES, default='remote', verbose_name='نوع شغل')
    salary_suggestion = models.CharField(max_length=255, blank=True, null=True, verbose_name='حقوق پیشنهادی')
    proposal = models.TextField(verbose_name='متن پیشنهاد')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ ثبت')

    def __str__(self):
        return f"{self.name} - {self.email}"

    class Meta:
        verbose_name = "درخواست شغلی"
        verbose_name_plural = "درخواست‌های شغلی"
        ordering = ["-created_at"]


# Hire - بخش استخدام (بنر دعوت به همکاری)

class Hire(models.Model):
    title = models.CharField(max_length=100, verbose_name='عنوان')
    # سوال غیرمستقیم برای ترغیب کاربر به کلیک روی دکمه استخدام
    rhetorical_question = models.CharField(max_length=150, verbose_name='سوال غیرمستقیم')
    description = models.TextField(verbose_name='توضیحات')
    background_image = models.ImageField(upload_to='hire/', verbose_name='تصویر پس زمینه')

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "همکاری"
        verbose_name_plural = "همکاری"


# ============================================================
# Testimonials - نظرات مشتریان
# ============================================================
class Testimonials(models.Model):
    # گزینه‌های عنوان بخش نظرات (برای انعطاف در نمایش)
    TITLE_CHOICES = [
        ('پژواک‌های درخشندگی', 'پژواک‌های درخشندگی'),
        ('نظرات مشتریان', 'نظرات مشتریان'),
        ('تجربه‌های همکاری', 'تجربه‌های همکاری'),
        ('چرا ما؟', 'چرا ما؟'),
    ]

    title = models.CharField(max_length=50, choices=TITLE_CHOICES, default='پژواک‌های درخشندگی', verbose_name='عنوان بخش')
    customer_name = models.CharField(max_length=100, verbose_name='نام مشتری')
    customer_area_activity = models.CharField(max_length=50, verbose_name='حوزه فعالیت مشتری')
    description = models.TextField(verbose_name='توضیحات')
    # عکس مشتری (اختیاری)
    customer_photo = models.ImageField(upload_to='testimonials/', verbose_name='عکس مشتری', blank=True, null=True)

    def __str__(self):
        return f"{self.customer_name} - {self.customer_area_activity}"

    class Meta:
        verbose_name = "نظر مشتری"
        verbose_name_plural = "نظرات مشتریان"


# ============================================================
# Blog - پست‌های وبلاگ
# ============================================================
class Blog(models.Model):
    # گزینه‌های عنوان بخش وبلاگ
    CATEGORY_TITLE_CHOICES = [
        ('آخرین مطالب', 'آخرین مطالب'),
        ('وبلاگ', 'وبلاگ'),
        ('مجله', 'مجله'),
        ('مقالات', 'مقالات'),
    ]

    category_title = models.CharField(max_length=50, choices=CATEGORY_TITLE_CHOICES, default='آخرین مطالب', verbose_name='عنوان بخش وبلاگ')
    topic = models.CharField(max_length=50, verbose_name='موضوع پست')
    post_title = models.CharField(max_length=255, verbose_name='عنوان پست')
    description = models.TextField(verbose_name='متن پست')
    post_photo = models.ImageField(upload_to='blog/', verbose_name='عکس پست')
    # تاریخ انتشار خودکار
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ انتشار')

    def __str__(self):
        return self.post_title

    class Meta:
        verbose_name = "پست"
        verbose_name_plural = "پست‌ها"
        ordering = ['-created_at']
        
        
# ============================================================
# FooterSocialLink - شبکه‌های اجتماعی نمایش داده‌شده در فوتر
# ============================================================
class FooterSocialLink(models.Model):
    name = models.CharField(max_length=50, verbose_name='نام شبکه')
    url = models.URLField(verbose_name='لینک')
    # آیکون شبکه اجتماعی (اختیاری، در قالب اگر نبود حرف اول نمایش داده می‌شود)
    social_icon = models.ImageField(upload_to='footer/social_link_icons/', blank=True, null=True, verbose_name='آیکون شبکه')
    order = models.PositiveIntegerField(default=0, verbose_name='ترتیب نمایش')

    def save(self, *args, **kwargs):
        # اگر order صفر یا None باشد، به‌صورت خودکار بعد از آخرین آیتم قرار می‌گیرد
        if self.order == 0 or self.order is None:
            last_order = FooterSocialLink.objects.aggregate(
                models.Max('order')
            )['order__max']
            self.order = (last_order or 0) + 1
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'شبکه اجتماعی در فوتر'
        verbose_name_plural = 'شبکه‌های اجتماعی در فوتر'
        ordering = ['order']
        

# ============================================================
# Footer - تنظیمات کلی فوتر سایت
# ============================================================
class Footer(models.Model):
    site_name = models.CharField(max_length=100, default='parsanova', verbose_name='نام سایت')
    copyright_text = models.CharField(
        max_length=255,
        default='تمامی حقوق محفوظ است.',
        verbose_name='متن کپی‌رایت'
    )
    # رابطه چندبه‌چند با شبکه‌های اجتماعی فوتر
    social_links = models.ManyToManyField(FooterSocialLink, blank=True, verbose_name='شبکه‌های اجتماعی')

    def __str__(self):
        return self.site_name

    class Meta:
        verbose_name = 'تنظیمات فوتر'
        verbose_name_plural = 'تنظیمات فوتر'