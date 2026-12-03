from django.contrib import admin
from django.utils.html import format_html
from django.utils.text import slugify
from .models import (
    HeroSection, About, SocialLink, Skill, SkillIcon,
    WorkExperience, EducationExperience, ServicesSection,
    Blog, PortfolioCategory, PortfolioItem,
    FreelanceRequest, JobRequest, Hire, Testimonials, FooterSocialLink, Footer
    )

def image_preview(obj, field_name, width=60, height=60, border_radius=0):
    # این تابع یک هلپر است که در متد های مختلف قابل استفاده است و برای ساخت پیشنمایش بند انگشتی یک فیلد تصویری استفاده میشود در پنل ادمین
    field = getattr(obj, field_name, None)  # تابع داخلی پایتون است که یک فیلد و آبجکت را میگیرد و در آین مثال فیلد تصویر را از آبجکت بگیرد
    
    if field:
        return format_html(
            '<img src="{}" style="width:{}px; height:{}px; border-radius:{}px; object-fit:cover;">',
            field.url, width, height, border_radius
        )
    return format_html(
        '<span style="color:red;"> - </span>'
    )

@admin.register(HeroSection)
class HeroSectionAdmin(admin.ModelAdmin):
    list_display = ['name', 'job_title', 'avatar_preview']  # در این قسمت ستون هایی در پنل ادمین نمایش داده میشود که میتواند نام فیلد باشد مثل دوتای اول و میتواند تابع باشد مثل سومین
    
    readonly_fields = ['avatar_preview_field']   # فیلد هایی که اینجا نوشته بشن قابل ویرلیش در پنل ادمین نیستن و فقط مشاهده میشوند و برای پیش نمایش تصویر استفاده میشود و کاربر میتواند اواار غعلی را ببیند بدون ذخیره مخجدد
    
    # برای گروه بندی فیلد ها در فرم ویرایش
    fieldsets = (
        ('اطلاعات اصلی', {
            'fields':('name', 'job_title', 'button_text'),
        }),
        ('فایل ها',{
            'fields':('avatar', 'avatar_preview_field', 'resume_file'),
        })
    )
    
    def avatar_preview(self, obj):
        return image_preview(obj, 'avatar', 50, 50, 5)
    
    avatar_preview.short_description = 'آواتار'
    
    
    def avatar_preview_field(self, obj):
        return image_preview(obj, 'avatar', 150, 200, 10)
    
    avatar_preview_field.short_description = 'پیش نمایش آواتار'
    
    
    def has_add_permission(self, request):
        '''
        برای جلوگیری از افزودن بیش از یک رکورد به جدول هیروسکشن
        این متد یکی از متد های مدل ادمین جنگو میباشد
        '''
        if HeroSection.objects.exists():
            return False
        # return True
        return super().has_add_permission(request= request)
    

'''
    با استتفاده از این لاین میتوانیم یکسری فرم های تودرتو برای بخش ویرایش یک مدل تعریف نماییم
    پنل ادمین دو مدل سوشیال لیننک و اسکیل را بتوانیم همزمان بدون نیاز به جابجایی بین صفحات ویرایش کنیم about مثلا در این مثال میخواهیم در فرم ویرایش مدل
    ردیف های جدول اینلاین شده به شکل فشرده نمایش میابد برای فیلد های کوتاه و جداول با تعداد فیلد زیاد TabularInline در روش
'''
class SocialLinkInline(admin.TabularInline):
    # هر اینلاین به یک مدل متصل میشود 
    model = SocialLink
    extra = 1  # تعداد ردیف های خالی برای افزودن رکورد جدید در اینجا یک ردیف خالی ایجاد میکند
    fields = ['name', 'icon', 'url', 'order']  # فیلد هایی که در جدول اینلاین نمایش داده میشود به ترتیب نوشتار همین لیست
    ordering = ['order']
        

class SkillIconInline(admin.TabularInline):
    model = SkillIcon
    extra = 1
    fields = ['icon_image', 'url']
    
class SkillInline(admin.TabularInline):
    model = Skill
    extra = 1
    fields = ['title', 'description', 'percentage', 'bg_color']
    show_change_link = True  # ایجاد یک لینک برای تغییر داد هر مهارت 

@admin.register(About)
class AboutAdmin(admin.ModelAdmin):
    list_display = ['name', 'job_title', 'signature_preview']
    
    inlines = [SocialLinkInline, SkillInline] # about لضلفه کردن اینلاین هایی که در بالا تعریف کردیم به فرم ویرایش 
    
    fieldsets = (
        (
            'اطلاعات اصلی', {
                'fields': ('quote', 'description', 'job_title', 'name')
            }
        ),
        (
            'تصاویر', {
                'fields': ('signature', 'signature_preview_field', 'main_image', 'main_image_preview')
            }
        ),
    )
    
    readonly_fields = ['signature_preview_field', 'main_image_preview']
    
    def signature_preview(self, obj):
        return image_preview(obj, 'signature', 50, 50, 5)
            
    signature_preview.short_description = 'امضای دیجیتال'
    
    def signature_preview_field(self, obj):
        return image_preview(obj, 'signature', 80, 30, 5)
            
    signature_preview_field.short_description = 'پیش نمایش امضای دیجیتال'
    
    def main_image_preview(self, obj):
        return image_preview(obj, 'main_image', 50, 50, 5)
            
    main_image_preview.short_description = 'پیش نمایش عکس اصلی'
    
    def has_add_permission(self, request):
        if About.objects.exists():
            return False
        # return True
        return super().has_add_permission(request= request)

@admin.register(SocialLink)
class SocialLinkAdmin(admin.ModelAdmin):

    # ستون‌های نمایش‌داده‌شده در جدول لیست ادمین
    # icon_preview یک متد سفارشی برای نمایش بندانگشتی آیکون است
    list_display = ['name', 'about', 'url', 'order', 'icon_preview']

    # ویرایش مستقیم فیلد order از داخل جدول لیست
    # (بدون نیاز به باز کردن صفحه‌ی ویرایش)
    # ⚠️ فیلد list_editable نباید اولین ستون list_display باشه
    list_editable = ['order']

    # فیلتر سایدبار ادمین بر اساس فیلد about
    # (کاربر می‌تونه رکوردها رو بر اساس About مربوطه فیلتر کنه)
    list_filter = ['about']

    # باکس جستجو روی فیلدهای name و url
    search_fields = ['name', 'url']

    # بهینه‌سازی کوئری ForeignKey
    # با JOIN گرفتن about در یک کوئری، از مشکل N+1 جلوگیری می‌شه
    list_select_related = ['about']

    # تعداد رکوردهای نمایش داده‌شده در هر صفحه (پیش‌فرض ۱۰۰)
    list_per_page = 20

    def icon_preview(self, obj):
        return image_preview(obj, 'icon', 30, 30)

    # عنوان ستون در هدر جدول ادمین
    icon_preview.short_description = 'آیکون'


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ['title', 'about', 'percentage', 'bg_color_preview']
    inlines = [SkillIconInline]
    # ویرایش مستقیم درصد از لیست
    list_editable = ['percentage']
    list_filter = ['about']
    search_fields = ['title', 'description']
    list_select_related = ['about']
    list_per_page = 20

    # نمایش رنگ پس‌زمینه به‌صورت مربع رنگی
    def bg_color_preview(self, obj):
        return format_html(
            '<span style="display:inline-block; width:20px; height:20px; '
            'background:{}; border-radius:4px; border:1px solid #ccc;"></span>',
            obj.bg_color
        )
    bg_color_preview.short_description = 'رنگ'


@admin.register(SkillIcon)
class SkillIconAdmin(admin.ModelAdmin):
    list_display = ['skill', 'icon_preview', 'url']
    list_filter = ['skill']
    # جستجو با نام مهارت مرتبط
    search_fields = ['skill__title']
    list_select_related = ['skill']
    list_per_page = 20

    def icon_preview(self, obj):
        return image_preview(obj, 'icon_image', 30, 30)
    icon_preview.short_description = 'آیکون'
    
@admin.register(WorkExperience)
class WorkExperienceAdmin(admin.ModelAdmin):
    list_display = ['company', 'position', 'start_year', 'end_year']
    list_filter = ['start_year', 'company']
    search_fields = ['company', 'position', 'description']
    # مرتب‌سازی پیش‌فرض بر اساس سال شروع
    ordering = ['start_year']
    list_per_page = 20
    save_on_top = True
    
    
# ============================================================
# EducationExperience - مدیریت سوابق تحصیلی
# ============================================================
@admin.register(EducationExperience)
class EducationExperienceAdmin(admin.ModelAdmin):
    list_display = ['university', 'degree', 'start_year', 'end_year']
    list_filter = ['start_year', 'university']
    search_fields = ['university', 'degree', 'description']
    ordering = ['start_year']
    list_per_page = 20
    save_on_top = True
    
    
    
# ============================================================
# ServicesSection - مدیریت بخش خدمات
# ============================================================
@admin.register(ServicesSection)
class ServicesSectionAdmin(admin.ModelAdmin):
    list_display = ['title', 'bg_color', 'color_preview', 'short_description']
    # ویرایش مستقیم رنگ از لیست
    list_editable = ['bg_color']
    search_fields = ['title', 'description']
    list_per_page = 20
    # نمایش دکمه ذخیره در بالای صفحه
    save_on_top = True

    # نمایش رنگ خدمات به‌صورت دایره رنگی
    def color_preview(self, obj):
        return format_html(
            '<span style="display:inline-block; width:25px; height:25px; '
            'background:{}; border-radius:50%; border:1px solid #ccc;"></span>',
            obj.bg_color
        )
    color_preview.short_description = 'پیش‌نمایش رنگ'

    # نمایش خلاصه توضیحات (۵۰ کاراکتر اول)
    def short_description(self, obj):
        if obj.description:
            return obj.description[:50] + '...' if len(obj.description) > 50 else obj.description
        return '—'
    short_description.short_description = 'توضیحات'
    

# ============================================================
# PortfolioCategory - دسته‌بندی پروژه‌ها
# ============================================================
@admin.register(PortfolioCategory)
class PortfolioCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    # پرکردن خودکار slug از روی نام
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']
    list_per_page = 20


# ============================================================
# PortfolioItem - آیتم‌های نمونه کار
# ============================================================
@admin.register(PortfolioItem)
class PortfolioItemAdmin(admin.ModelAdmin):
    list_display = ['title', 'thumbnail_preview', 'display_categories', 'link']
    list_filter = ['categories']
    search_fields = ['title', 'description']
    filter_horizontal = ['categories']    # انتخاب چندگانه دسته‌بندی‌ها با ویجت دو جعبه‌ای
    list_per_page = 12
    save_on_top = True
    fieldsets = (
        ('اطلاعات اصلی', {
            'fields': ('title', 'description', 'categories', 'link')
        }),
        ('تصاویر', {
            'fields': ('thumbnail_picture', 'thumbnail_preview_field','main_picture', 'main_preview_field')
        }),
    )
    readonly_fields = ['thumbnail_preview_field', 'main_preview_field']

    # بندانگشتی تصویر در لیست
    def thumbnail_preview(self, obj):
        return image_preview(obj, 'thumbnail_picture', 60, 60)
    thumbnail_preview.short_description = 'بندانگشتی'

    # نمایش دسته‌بندی‌ها با جداکننده
    def display_categories(self, obj):
        return " | ".join([cat.name for cat in obj.categories.all()])
    display_categories.short_description = 'دسته‌بندی‌ها'
    
    # پیش‌نمایش تصویر بندانگشتی در فرم
    def thumbnail_preview_field(self, obj):
        if obj.thumbnail_picture:
            return format_html('<img src="{}" style="max-width:100px; border-radius:5px;" />',obj.thumbnail_picture.url)
        return '—'
    thumbnail_preview_field.short_description = 'پیش‌نمایش تصویر بندانگشتی'

    # پیش‌نمایش تصویر اصلی در فرم
    def main_preview_field(self, obj):
        if obj.main_picture:
            return format_html('<img src="{}" style="max-width:200px; border-radius:10px;" />',obj.main_picture.url)
        return '—'
    main_preview_field.short_description = 'پیش‌نمایش تصویر اصلی'


# ============================================================
# FreelanceRequest (فقط خواندنی - داده ورودی کاربران)
# ============================================================
@admin.register(FreelanceRequest)
class FreelanceRequestAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'rate_type', 'created_at']
    list_filter = ['rate_type', 'created_at']
    search_fields = ['name', 'email', 'proposal']
    # تمام فیلدها فقط خواندنی
    readonly_fields = ['name', 'email', 'rate_type', 'special_offer', 'proposal', 'created_at']
    # نوار ناوبری تاریخی
    date_hierarchy = 'created_at'
    list_per_page = 20
    # جدیدترین در ابتدا
    ordering = ['-created_at']

    # جلوگیری از افزودن رکورد
    def has_add_permission(self, request):
        return False

    # جلوگیری از ویرایش
    def has_change_permission(self, request, obj=None):
        return False


# ============================================================
# JobRequest (فقط خواندنی - داده ورودی کاربران)
# ============================================================
@admin.register(JobRequest)
class JobRequestAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'job_type', 'salary_suggestion', 'created_at']
    list_filter = ['job_type', 'created_at']
    search_fields = ['name', 'email', 'proposal']
    readonly_fields = ['name', 'email', 'job_type', 'salary_suggestion', 'proposal', 'created_at']
    date_hierarchy = 'created_at'
    list_per_page = 20
    ordering = ['-created_at']

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False


# ============================================================
# Hire - بخش استخدام (بنر دعوت به همکاری)
# ============================================================
@admin.register(Hire)
class HireAdmin(admin.ModelAdmin):
    list_display = ['title', 'rhetorical_question', 'background_preview']
    fieldsets = (
        ('اطلاعات اصلی', {
            'fields': ('title', 'rhetorical_question', 'description')
        }),
        ('تصویر', {
            'fields': ('background_image', 'background_preview_field')
        }),
    )
    readonly_fields = ['background_preview_field']

    # بندانگشتی پس‌زمینه در لیست
    def background_preview(self, obj):
        return image_preview(obj, 'background_image', 60, 40)
    background_preview.short_description = 'پس‌زمینه'

    # پیش‌نمایش تصویر پس‌زمینه در فرم
    def background_preview_field(self, obj):
        if obj.background_image:
            return format_html('<img src="{}" style="max-width:300px; border-radius:10px;" />', obj.background_image.url)
        return '—'
    background_preview_field.short_description = 'پیش‌نمایش تصویر'

    # فقط یک رکورد مجاز است
    def has_add_permission(self, request):
        if Hire.objects.exists():
            return False
        return True


# ============================================================
# Testimonials - نظرات مشتریان
# ============================================================
@admin.register(Testimonials)
class TestimonialsAdmin(admin.ModelAdmin):
    list_display = ['customer_name', 'title', 'customer_area_activity', 'photo_preview']
    # ویرایش مستقیم عنوان از لیست
    list_editable = ['title']
    list_filter = ['title', 'customer_area_activity']
    search_fields = ['customer_name', 'description']
    list_per_page = 20
    save_on_top = True

    # بندانگشتی عکس مشتری
    def photo_preview(self, obj):
        return image_preview(obj, 'customer_photo', 40, 40)
    photo_preview.short_description = 'عکس'

    # بازنویسی متد ذخیره برای یکسان‌سازی عنوان همه نظرات
    def save_model(self, request, obj, form, change):
        # وقتی یکی از نظرات ذخیره میشه، عنوان برای همه‌ی نظرات یکسان بشه
        if obj.title:
            Testimonials.objects.exclude(pk=obj.pk).update(title=obj.title)
        super().save_model(request, obj, form, change)


# ============================================================
# Blog - پست‌های وبلاگ
# ============================================================
@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ['post_title', 'category_title', 'topic', 'photo_preview', 'created_at']
    # ویرایش مستقیم category_title از لیست
    list_editable = ['category_title']
    list_filter = ['category_title', 'topic', 'created_at']
    search_fields = ['post_title', 'description']
    date_hierarchy = 'created_at'
    list_per_page = 15
    save_on_top = True

    # بندانگشتی عکس پست
    def photo_preview(self, obj):
        return image_preview(obj, 'post_photo', 50, 50)
    photo_preview.short_description = 'عکس'

    # بازنویسی متد ذخیره برای یکسان‌سازی عنوان بخش همه پست‌ها
    def save_model(self, request, obj, form, change):
        # وقتی یکی از پست‌ها ذخیره میشه، عنوان بخش برای همه‌ی پست‌ها یکسان بشه
        if obj.category_title:
            Blog.objects.exclude(pk=obj.pk).update(category_title=obj.category_title)
        super().save_model(request, obj, form, change)


# ============================================================
# FooterSocialLink - شبکه‌های اجتماعی فوتر
# ============================================================
@admin.register(FooterSocialLink)
class FooterSocialLinkAdmin(admin.ModelAdmin):
    list_display = ['name', 'url', 'order', 'icon_preview']
    list_editable = ['order']
    search_fields = ['name', 'url']
    ordering = ['order']
    list_per_page = 20

    def icon_preview(self, obj):
        return image_preview(obj, 'social_icon', 30, 30)
    icon_preview.short_description = 'آیکون'


# ============================================================
# Footer - تنظیمات فوتر سایت
# ============================================================
@admin.register(Footer)
class FooterAdmin(admin.ModelAdmin):
    list_display = ['site_name', 'copyright_text']
    # انتخاب چندگانه شبکه‌های اجتماعی با ویجت دو جعبه‌ای
    # فقط آیتم‌های جعبه‌ی راست (Chosen) توی فوتر نمایش داده می‌شن
    filter_horizontal = ['social_links']
    fieldsets = (
        ('اطلاعات اصلی', {
            'fields': ('site_name', 'copyright_text')
        }),
        ('شبکه‌های اجتماعی', {
            'fields': ('social_links',)
        }),
    )

    # فقط یک رکورد مجاز است
    def has_add_permission(self, request):
        if Footer.objects.exists():
            return False
        return True