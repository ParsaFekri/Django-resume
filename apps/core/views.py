from django.shortcuts import render, redirect
from django.contrib import messages
from django.utils import timezone
from django.views.decorators.csrf import csrf_protect
from django.views.decorators.http import require_http_methods     #  GET , POST برای محدود های متد های مجاز 
from django.db import transaction    # برای اجرای اتمیک عملیات دیتابیس همه یا هیج

from .models import (
    HeroSection,
    About,
    WorkExperience,
    EducationExperience,
    ServicesSection,
    Blog,
    PortfolioCategory,
    PortfolioItem,
    Hire,
    Footer,
    Testimonials,
    JobRequest,
    FreelanceRequest
)


def _save_freelance_request(request):
    """
    ذخیره‌ی درخواست فریلنسری از روی داده‌های POST.
    
    این تابع وقتی صدا زده می‌شود که کاربر در تب «فریلنسر» مودال استخدام،
    فرم را پر کرده و ارسال کرده باشد.
    """
    return FreelanceRequest.objects.create(
        name=request.POST.get('Name', '').strip(),                       # نام کاربر (حذف فاصله اضافی)
        email=request.POST.get('Email', '').strip(),                     # ایمیل
        rate_type=request.POST.get('rate_type', 'fixed'),                # نوع نرخ (ثابت/ساعتی)
        special_offer=request.POST.get('special_offer', '').strip(),     # پیشنهاد ویژه
        proposal=request.POST.get('your-comment', '').strip(),           # متن نامه پیشنهاد
    )


def _save_job_request(request):
    """
    ذخیره‌ی درخواست شغلی از روی داده‌های POST.
    
    این تابع وقتی صدا زده می‌شود که کاربر در تب «شغل» مودال استخدام،
    فرم را پر کرده و ارسال کرده باشد.
    """
    return JobRequest.objects.create(
        name=request.POST.get('Name', '').strip(),                           # نام کاربر
        email=request.POST.get('Email', '').strip(),                         # ایمیل
        job_type=request.POST.get('job_type', 'remote'),                     # نوع شغل (مجازی/اداری)
        salary_suggestion=request.POST.get('salary_suggestion', '').strip(), # حقوق پیشنهادی
        proposal=request.POST.get('your-comment', '').strip(),               # متن نامه پیشنهاد
    )

def home_view(request):
    hero_section = HeroSection.objects.first()
    
    about =  (
        About.objects.prefetch_related(   # برای واکشی روابط چند به چند و یک به چند در یک کوئری بهینه
            'social_links',   # About شبکه های اجتماعی مربوط به 
            'skills__icons'   # مهارت ها و آیکون های مهارت ها
        ).first()
    )
    
    work_experience = WorkExperience.objects.all().order_by('start_year')
    
    education_experience = EducationExperience.objects.all().order_by('start_year')
    
    services = ServicesSection.objects.all()
    
# --- بخش Portfolio ---
    # تمام دسته‌بندی‌ها برای ساخت دکمه‌های فیلتر در قالب
    categories = PortfolioCategory.objects.all()
    
    # prefetch_related برای واکشی دسته‌بندی‌های هر آیتم پروژه به‌صورت بهینه
    portfolio_items = (
        PortfolioItem.objects
        .prefetch_related('categories')
        .all()
    )
    
    # --- بخش Hire ---
    # اولین رکورد از مدل Hire (فقط یک رکورد مجاز است)
    hire = Hire.objects.first()

    # --- بخش Testimonials ---
    # تمام نظرات مشتریان
    testimonials = Testimonials.objects.all()

    # --- بخش Blog ---
    # پست‌های وبلاگ مرتب‌شده از جدید به قدیم
    blog = Blog.objects.all().order_by('-created_at')

    # --- بخش Footer با روابط ---
    # فوتر همراه با شبکه‌های اجتماعی مربوطه (prefetch برای بهینه‌سازی)
    footer = (
        Footer.objects.prefetch_related('social_links').first()
    )
    
    context = {
        'hero_section':hero_section,
        'about':about,
        'work_experience':work_experience,
        'education_experience':education_experience,
        'services':services,
        'blog':blog,
        'categories':categories,
        'portfolio_items':portfolio_items,
        # Hire
        'hire': hire,
        # Testimonials
        'testimonials': testimonials,
        # Blog
        'blog': blog,
        # Footer
        'footer': footer,
        # سال جاری برای نمایش در کپی‌رایت فوتر
        'current_year': timezone.now().year,
    }
    return render(request, 'index.html', context)


# ============================================================
# 🎯 ویو فرم تماس (Contact)
# ============================================================

# دکوراتور محافظت CSRF - از ارسال درخواست‌های جعلی از سایت‌های دیگر جلوگیری می‌کند
@csrf_protect
# دکوراتور محدودکننده متدها - فقط GET و POST مجاز هستند
@require_http_methods(["GET", "POST"])
def contact(request):
    """
    مدیریت ارسال فرم‌های استخدام (فریلنسری و شغلی).
    
    - GET: ریدایرکت به صفحه اصلی (چون این ویو فقط برای پردازش POST طراحی شده)
    - POST: تشخیص نوع فرم (فریلنسر یا شغل) و ذخیره در دیتابیس و نمایش پیام
    """
    # اگر درخواست POST نبود (مثلاً GET باشد)، کاربر به صفحه اصلی هدایت می‌شود
    if request.method != 'POST':
        return redirect('core:index')

    # --- استخراج داده‌های مشترک بین دو فرم ---
    name = request.POST.get('Name', '').strip()      # نام کاربر (حذف فاصله اضافی)
    email = request.POST.get('Email', '').strip()    # ایمیل کاربر

    # --- اعتبارسنجی ساده: نام و ایمیل نباید خالی باشند ---
    if not name or not email:
        # افزودن پیام خطا به سیستم پیام‌ها برای نمایش در قالب
        messages.error(request, 'لطفاً نام و ایمیل خود را وارد کنید.')
        return redirect('core:index')

    try:
        # اجرای اتمیک - اگر خطایی رخ دهد، هیچ تغییری در دیتابیس اعمال نمی‌شود
        with transaction.atomic():
            # تشخیص نوع فرم بر اساس فیلدهای منحصربه‌فرد
            if 'rate_type' in request.POST:
                # فرم فریلنسری - چون فیلد rate_type فقط در این فرم وجود دارد
                _save_freelance_request(request)
                # نمایش پیام موفقیت
                messages.success(request, '✅ درخواست فریلنسری شما با موفقیت ثبت شد!')

            elif 'job_type' in request.POST:
                # فرم شغلی - چون فیلد job_type فقط در این فرم وجود دارد
                _save_job_request(request)
                # نمایش پیام موفقیت
                messages.success(request, '✅ درخواست شغلی شما با موفقیت ثبت شد!')

            else:
                # اگر هیچ‌کدام از فیلدهای منحصربه‌فرد وجود نداشت، نوع فرم نامشخص است
                messages.error(request, '❌ خطا در تشخیص نوع فرم!')

    except Exception as e:
        # در صورت بروز هر خطایی در فرآیند ذخیره، پیام خطا با متن آن نمایش داده می‌شود
        messages.error(request, f'❌ خطا در ثبت درخواست: {str(e)}')

    # در همه حالت‌ها، کاربر به صفحه اصلی هدایت می‌شود
    return redirect('core:index')