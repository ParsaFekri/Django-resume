import logging

from django.contrib import messages
from django.db import transaction
from django.shortcuts import render, redirect
from django.utils import timezone
from django.views.decorators.csrf import csrf_protect
from django.views.decorators.http import require_http_methods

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
    FreelanceRequest,
)

logger = logging.getLogger(__name__)


def _save_freelance_request(request):
    rate_type = request.POST.get('rate_type', 'fixed')
    if rate_type not in dict(FreelanceRequest.RATE_CHOICES):
        rate_type = 'fixed'

    return FreelanceRequest.objects.create(
        name=request.POST.get('Name', '').strip(),
        email=request.POST.get('Email', '').strip(),
        rate_type=rate_type,
        special_offer=request.POST.get('special_offer', '').strip(),
        proposal=request.POST.get('your-comment', '').strip(),
    )


def _save_job_request(request):
    job_type = request.POST.get('job_type', 'remote')
    if job_type not in dict(JobRequest.JOB_TYPE_CHOICES):
        job_type = 'remote'

    return JobRequest.objects.create(
        name=request.POST.get('Name', '').strip(),
        email=request.POST.get('Email', '').strip(),
        job_type=job_type,
        salary_suggestion=request.POST.get('salary_suggestion', '').strip(),
        proposal=request.POST.get('your-comment', '').strip(),
    )


def home_view(request):
    about = About.objects.prefetch_related('social_links', 'skills__icons').first()

    context = {
        'hero_section': HeroSection.objects.first(),
        'about': about,
        'work_experience': WorkExperience.objects.all(),
        'education_experience': EducationExperience.objects.all(),
        'services': ServicesSection.objects.all(),
        'categories': PortfolioCategory.objects.all(),
        'portfolio_items': PortfolioItem.objects.prefetch_related('categories'),
        'hire': Hire.objects.first(),
        'testimonials': Testimonials.objects.all(),
        'blog': Blog.objects.all(),
        'footer': Footer.objects.prefetch_related('social_links').first(),
        'current_year': timezone.now().year,
    }
    return render(request, 'index.html', context)


@csrf_protect
@require_http_methods(["GET", "POST"])
def contact(request):
    """فرم‌های مودال استخدام (فریلنسر و شغل) را ذخیره می‌کند."""
    if request.method != 'POST':
        return redirect('core:index')

    name = request.POST.get('Name', '').strip()
    email = request.POST.get('Email', '').strip()

    if not name or not email:
        messages.error(request, 'لطفاً نام و ایمیل خود را وارد کنید.')
        return redirect('core:index')

    try:
        with transaction.atomic():
            # rate_type فقط در فرم فریلنسر و job_type فقط در فرم شغلی هست
            if 'rate_type' in request.POST:
                _save_freelance_request(request)
                messages.success(request, 'درخواست فریلنسری شما با موفقیت ثبت شد.')
            elif 'job_type' in request.POST:
                _save_job_request(request)
                messages.success(request, 'درخواست شغلی شما با موفقیت ثبت شد.')
            else:
                messages.error(request, 'نوع فرم مشخص نیست.')
    except Exception:
        logger.exception('خطا در ثبت فرم استخدام')
        messages.error(request, 'ثبت درخواست با خطا مواجه شد، لطفاً دوباره تلاش کنید.')

    return redirect('core:index')
