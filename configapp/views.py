from django.shortcuts import render , redirect , get_object_or_404
from .forms import *
from django.contrib.auth import  login
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from django.contrib import messages
from .models import *
import requests
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import cm
from django.http import JsonResponse, HttpResponse
from io import BytesIO
from reportlab.lib.units import inch
import traceback
import json
import requests
from django.template.loader import render_to_string
from weasyprint import HTML


# Create your views here.

def edit_home_about(request):
    try:
        profile = Profile.objects.first()
        if not profile:
            profile = Profile.objects.create(
                full_name="Ismingiz",
                title="Lavozimingiz",
                phone="+998 00 000 00 00",
                city="Shahringiz"
            )
    except:
        profile = Profile.objects.create(
            full_name="Ismingiz",
            title="Lavozimingiz",
            phone="+998 00 000 00 00",
            city="Shahringiz"
        )

    if request.method == 'POST':
        form = HomeAboutForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "✅ Ma'lumotlar saqlandi!")
            return redirect('edit_home_about')
    else:
        form = HomeAboutForm(instance=profile)

    return render(request, 'edit_home_about.html', {
        'form': form,
        'profile': profile
    })


def edit_skills(request):
    skills = Skill.objects.all()

    if request.method == 'POST':
        form = SkillForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "✅ Skill muvaffaqiyatli qo'shildi!")
            return redirect('edit_skills')
        else:
            messages.error(request, "❌ Formani to'ldirishda xatolik!")
    else:
        form = SkillForm()

    context = {
        'skills': skills,
        'form': form,
    }
    return render(request, 'edit_skills.html', context)



def edit_skill(request, pk):
    skill = get_object_or_404(Skill, pk=pk)

    if request.method == 'POST':
        form = SkillForm(request.POST, instance=skill)
        if form.is_valid():
            form.save()
            messages.success(request, "✅ Skill muvaffaqiyatli yangilandi!")
            return redirect('edit_skills')
    else:
        form = SkillForm(instance=skill)

    context = {
        'form': form,
        'skill': skill,
        'is_edit': True,
    }
    return render(request, 'edit_skills.html', context)

def delete_skill(request, pk):
    skill = get_object_or_404(Skill, pk=pk)

    if request.method == 'POST':
        skill_name = skill.name
        skill.delete()
        messages.success(request, f"✅ '{skill_name}' skill muvaffaqiyatli o'chirildi!")
        return redirect('edit_skills')

    skill_name = skill.name
    skill.delete()
    messages.success(request, f"✅ '{skill_name}' skill muvaffaqiyatli o'chirildi!")
    return redirect('edit_skills')


def edit_experiences(request):

    experiences = Experience.objects.all().order_by('order', '-start_date')

    if request.method == 'POST':
        form = ExperienceForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "✅ Tajriba muvaffaqiyatli qo'shildi!")
            return redirect('edit_experiences')
        else:
            messages.error(request, "❌ Formani to'ldirishda xatolik!")
    else:
        form = ExperienceForm()

    context = {
        'experiences': experiences,
        'form': form,
    }
    return render(request, 'edit_experiences.html', context)


def edit_experience(request, pk):

    experience = get_object_or_404(Experience, pk=pk)

    if request.method == 'POST':
        form = ExperienceForm(request.POST, instance=experience)
        if form.is_valid():
            form.save()
            messages.success(request, "✅ Tajriba muvaffaqiyatli yangilandi!")
            return redirect('edit_experiences')
    else:
        form = ExperienceForm(instance=experience)

    context = {
        'form': form,
        'experience': experience,
        'is_edit': True,
    }
    return render(request, 'edit_experiences.html', context)


def delete_experience(request, pk):

    experience = get_object_or_404(Experience, pk=pk)

    if request.method == 'POST':
        experience_name = experience.title
        experience.delete()
        messages.success(request, f"✅ '{experience_name}' tajriba muvaffaqiyatli o'chirildi!")
        return redirect('edit_experiences')

    experience_name = experience.title
    experience.delete()
    messages.success(request, f"✅ '{experience_name}' tajriba muvaffaqiyatli o'chirildi!")
    return redirect('edit_experiences')


def experiences_list(request):

    experiences = Experience.objects.all().order_by('order', '-start_date')

    work_experiences = experiences.filter(experience_type='work')
    education_experiences = experiences.filter(experience_type='education')
    summary_experiences = experiences.filter(experience_type='summary')

    context = {
        'work_experiences': work_experiences,
        'education_experiences': education_experiences,
        'summary_experiences': summary_experiences,
        'all_experiences': experiences,
    }

    return render(request, 'experiences_list.html', context)


def edit_portfoli(request):
    categories = PortfolioCategory.objects.all()
    portfolios = PortfolioItem.objects.all()


    category_form = None
    portfolio_form = None
    edit_category_id = None
    edit_portfolio_id = None

    if 'add_category' in request.POST:
        category_form = CategoryForm(request.POST)
        if category_form.is_valid():
            category_form.save()
            return redirect('edit_portfoli')
    elif 'edit_category' in request.POST:
        edit_category_id = request.POST.get('edit_category_id')
        if edit_category_id:
            category = get_object_or_404(PortfolioCategory, id=edit_category_id)
            category_form = CategoryForm(request.POST, instance=category)
            if category_form.is_valid():
                category_form.save()
                return redirect('edit_portfoli')
    elif 'delete_category' in request.POST:
        category_id = request.POST.get('delete_category_id')
        if category_id:
            category = get_object_or_404(PortfolioCategory, id=category_id)
            category.delete()
            return redirect('edit_portfoli')

    if 'add_portfolio' in request.POST:
        portfolio_form = PortfolioForm(request.POST, request.FILES)
        if portfolio_form.is_valid():
            portfolio_form.save()
            return redirect('edit_portfoli')
    elif 'edit_portfolio' in request.POST:
        edit_portfolio_id = request.POST.get('edit_portfolio_id')
        if edit_portfolio_id:
            portfolio = get_object_or_404(PortfolioItem, id=edit_portfolio_id)
            portfolio_form = PortfolioForm(request.POST, request.FILES, instance=portfolio)
            if portfolio_form.is_valid():
                portfolio_form.save()
                return redirect('edit_portfoli')
    elif 'delete_portfolio' in request.POST:
        portfolio_id = request.POST.get('delete_portfolio_id')
        if portfolio_id:
            portfolio = get_object_or_404(PortfolioItem, id=portfolio_id)
            portfolio.delete()
            return redirect('edit_portfoli')

    if 'get_edit_category' in request.GET:
        edit_category_id = request.GET.get('edit_category_id')
        if edit_category_id:
            category = get_object_or_404(PortfolioCategory, id=edit_category_id)
            category_form = CategoryForm(instance=category)


    if 'get_edit_portfolio' in request.GET:
        edit_portfolio_id = request.GET.get('edit_portfolio_id')
        if edit_portfolio_id:
            portfolio = get_object_or_404(PortfolioItem, id=edit_portfolio_id)
            portfolio_form = PortfolioForm(instance=portfolio)

    context = {
        'categories': categories,
        'portfolios': portfolios,
        'category_form': category_form or CategoryForm(),
        'portfolio_form': portfolio_form or PortfolioForm(),
        'edit_category_id': edit_category_id,
        'edit_portfolio_id': edit_portfolio_id,
    }
    return render(request, 'edit_portfoli.html', context)


def edit_services(request):

    services = Service.objects.all()

    service_form = None
    edit_service_id = None

    if 'add_service' in request.POST:
        service_form = ServiceForm(request.POST)
        if service_form.is_valid():
            service_form.save()
            return redirect('edit_services')


    elif 'edit_service' in request.POST:
        edit_service_id = request.POST.get('edit_service_id')
        if edit_service_id:
            service = get_object_or_404(Service, id=edit_service_id)
            service_form = ServiceForm(request.POST, instance=service)
            if service_form.is_valid():
                service_form.save()
                return redirect('edit_services')


    elif 'delete_service' in request.POST:
        service_id = request.POST.get('delete_service_id')
        if service_id:
            service = get_object_or_404(Service, id=service_id)
            service.delete()
            return redirect('edit_services')


    if 'get_edit' in request.GET:
        edit_service_id = request.GET.get('edit_service_id')
        if edit_service_id:
            service = get_object_or_404(Service, id=edit_service_id)
            service_form = ServiceForm(instance=service)

    if 'toggle_active' in request.POST:
        service_id = request.POST.get('service_id')
        if service_id:
            service = get_object_or_404(Service, id=service_id)
            service.is_active = not service.is_active
            service.save()
            return redirect('edit_services')

    if not service_form:
        service_form = ServiceForm()

    context = {
        'services': services,
        'service_form': service_form,
        'edit_service_id': edit_service_id,
    }

    return render(request, 'edit_services.html', context)


def edit_contact(request):
    contact_info = ContactInfo.objects.first()

    if request.method == 'POST':
        if contact_info:
            form = ContactInfoForm_1(request.POST, instance=contact_info)
        else:
            form = ContactInfoForm_1(request.POST)

        if form.is_valid():
            # delete_phone flag'ini olish
            delete_phone = request.POST.get('delete_phone') == 'true'

            if delete_phone:
                # Telefonni bo'sh qilish
                instance = form.save(commit=False)
                instance.phone = ''
                instance.save()
                messages.success(request, 'Telefon raqami muvaffaqiyatli o\'chirildi!')
            else:
                # Oddiy saqlash
                form.save()
                messages.success(request, 'Aloqa ma\'lumotlari muvaffaqiyatli saqlandi!')

            return redirect('edit_contact')
        else:
            messages.error(request, 'Ma\'lumotlarni saqlashda xatolik yuz berdi. Iltimos, qaytadan urinib ko\'ring.')

    if contact_info:
        form = ContactInfoForm_1(instance=contact_info)
        is_edit = True
    else:
        form = ContactInfoForm_1()
        is_edit = False

    context = {
        'contact_info': contact_info,
        'form': form,
        'is_edit': is_edit,
    }

    return render(request, 'edit_contact.html', context)

def user_login(request):
    if request.method == 'POST':
        form = UserLoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            if user.is_superuser:
                return redirect('admin_panel')
            else:
                return redirect('home')
        else:
            messages.error(request, 'Login yoki parol noto‘g‘ri!')
            return redirect('login')  
    else:
        form = UserLoginForm()
    return render(request, 'login.html', {'form': form})


def admin_panel(request):
    return render(request, "admin.html")

def index(request):
    try:
        profile = Profile.objects.filter(is_active=True).first()
    except Profile.DoesNotExist:
        profile = None

    context = {
        'profile': Profile.objects.filter(is_active=True).first(),
        'skills': Skill.objects.all().order_by('order'),
        'services': Service.objects.filter(is_active=True).order_by('order'),
        'portfolio_categories': PortfolioCategory.objects.all().order_by('order'),
        'portfolio_items': PortfolioItem.objects.all().order_by('order'),
        'summary': Experience.objects.filter(experience_type='summary').first(),
        'educations': Experience.objects.filter(experience_type='education').order_by('-start_date'),
        'work_experiences': Experience.objects.filter(experience_type='work').order_by('-start_date'),
        'contact_info': ContactInfo.objects.filter(is_active=True).first(),
        'RECAPTCHA_SITE_KEY': settings.RECAPTCHA_SITE_KEY,

    }
    context['summary'] = Experience.objects.filter(experience_type='summary').first()
    context['educations'] = Experience.objects.filter(experience_type='education')
    context['work_experiences'] = Experience.objects.filter(experience_type='work')
    
    return render(request, 'index.html', context)



@require_POST
@csrf_exempt
def contact_submit(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            contact_message = form.save()
            try:
                if settings.EMAIL_HOST_USER:
                    subject = f"Yangi xabar: {contact_message.subject}"
                    message = f"""
                    Ism: {contact_message.name}
                    Email: {contact_message.email}
                    Mavzu: {contact_message.subject}
                    
                    Xabar:
                    {contact_message.message}
                    
                    --------------------
                    Bu xabar veb-sayt orqali yuborilgan.
                    """
                    send_mail(
                        subject,
                        message,
                        settings.DEFAULT_FROM_EMAIL,
                        [settings.ADMIN_EMAIL],
                        fail_silently=False,
                    )
            except:
                pass
            
            return JsonResponse({
                'success': True,
                'message': 'Xabaringiz muvaffaqiyatli yuborildi!'
            })
        else:
            return JsonResponse({
                'success': False,
                'errors': form.errors.as_json()
            })
    
    return JsonResponse({
        'success': False,
        'error': 'Noto\'g\'ri so\'rov'
    })

def portfolio_detail(request, pk):
    item = get_object_or_404(PortfolioItem, pk=pk)
    return render(request, 'portfolio_detail.html', {'item': item})


# def wrap_text(text, max_chars):
#     if not text:
#         return []
#     words = text.split()
#     lines = []
#     current_line = []
#     current_length = 0
#
#     for word in words:
#         if current_length + len(word) + 1 <= max_chars:
#             current_line.append(word)
#             current_length += len(word) + 1
#         else:
#             lines.append(' '.join(current_line))
#             current_line = [word]
#             current_length = len(word)
#
#     if current_line:
#         lines.append(' '.join(current_line))
#
#     return lines
#
#
# def verify_recaptcha_v2(token):
#     try:
#         data = {
#             'secret': settings.RECAPTCHA_SECRET_KEY,
#             'response': token
#         }
#
#         response = requests.post(
#             'https://www.google.com/recaptcha/api/siteverify',
#             data=data,
#             timeout=10
#         )
#         result = response.json()
#
#         print(f"reCAPTCHA v2 natijasi: {result}")
#
#         return result.get('success', False), result.get('error-codes', [])
#
#     except Exception as e:
#         print(f"reCAPTCHA v2 tekshirishda xato: {str(e)}")
#         return False, ['verification-error']
#
#
# def download_resume(request):
#     print(f"\n{'=' * 50}")
#     print("PDF yuklash so'rovi qabul qilindi")
#     print(f"Method: {request.method}")
#     print(f"Content-Type: {request.content_type}")
#
#     # Token olish
#     token = None
#
#     # 1. JSON body dan token olish
#     if request.body and request.content_type == 'application/json':
#         try:
#             data = json.loads(request.body)
#             token = data.get('token') or data.get('recaptcha_token')
#             print(token)
#             print(f"JSON body dan token olingan")
#         except Exception as e:
#             print(f"JSON parse xatosi: {e}")
#
#     # 2. POST form data dan token olish
#     if not token and request.method == 'POST':
#         token = request.POST.get('token') or request.POST.get('recaptcha_token')
#         print(f"POST form dan token olingan")
#
#     # 3. GET parametrlaridan token olish
#     if not token and request.method == 'GET':
#         token = request.GET.get('token') or request.GET.get('recaptcha_token')
#         print(f"GET parametrlaridan token olingan")
#
#     print(f"Token mavjud: {'Ha' if token else 'Yo\'q'}")
#     print(f"Token uzunligi: {len(token) if token else 0}")
#     if token:
#         print(f"Token oxiri: ...{token[-20:]}")
#
#     if not token:
#         return JsonResponse({
#             'success': False,
#             'error': 'reCAPTCHA token topilmadi. Iltimos, qaytadan urinib ko\'ring.'
#         }, status=400)
#
#     success, error_codes = verify_recaptcha_v2(token)
#
#     if not success:
#         print(f"reCAPTCHA muvaffaqiyatsiz: {error_codes}")
#
#         error_messages = {
#             'missing-input-secret': 'Server sozlamalarida xato.',
#             'invalid-input-secret': 'Server sozlamalarida xato.',
#             'missing-input-response': 'Token topilmadi.',
#             'invalid-input-response': 'Noto\'g\'ri token.',
#             'bad-request': 'Noto\'g\'ri so\'rov.',
#             'timeout-or-duplicate': 'Token muddati tugagan yoki takrorlanmoqda.',
#             'verification-error': 'Tekshirishda xato.'
#         }
#
#         error_message = 'Robot tekshiruvi muvaffaqiyatsiz. Iltimos, qaytadan urinib ko\'ring.'
#         for code in error_codes:
#             if code in error_messages:
#                 error_message = error_messages[code]
#                 break
#
#         return JsonResponse({
#             'success': False,
#             'error': error_message,
#             'error_codes': error_codes
#         }, status=400)
#
#     print(f"reCAPTCHA muvaffaqiyatli! PDF yaratish boshlandi...")
#
#     try:
#         buffer = BytesIO()
#         p = canvas.Canvas(buffer, pagesize=A4)
#
#         width, height = A4
#         margin = 50
#         y = height - 60
#
#         profile = Profile.objects.filter(is_active=True).first()
#         if profile:
#             # PROFILE SECTION
#             p.setFont("Helvetica-Bold", 24)
#             p.drawString(margin, y, profile.full_name or "")
#             y -= 30
#
#             p.setFont("Helvetica-BoldOblique", 16)
#             p.drawString(margin, y, profile.title or "")
#             y -= 40
#
#             # Short Bio
#             if profile.short_bio:
#                 p.setFont("Helvetica", 12)
#                 lines = wrap_text(profile.short_bio, 85)
#                 for line in lines:
#                     if y < 60:
#                         p.showPage()
#                         y = height - 60
#                         p.setFont("Helvetica", 12)
#                     p.drawString(margin, y, line)
#                     y -= 16
#                 y -= 10
#
#             # Contact Info
#             p.setFont("Helvetica-Bold", 12)
#             p.drawString(margin, y, "Aloqa Ma'lumotlari:")
#             y -= 20
#
#             p.setFont("Helvetica", 10)
#             contact_info = []
#             if profile.email:
#                 contact_info.append(f"Email: {profile.email}")
#             if profile.phone:
#                 contact_info.append(f"Telefon: {profile.phone}")
#             if profile.city:
#                 contact_info.append(f"Shahar: {profile.city}")
#             if profile.website:
#                 contact_info.append(f"Vebsayt: {profile.website}")
#
#             for info in contact_info:
#                 if y < 60:
#                     p.showPage()
#                     y = height - 60
#                     p.setFont("Helvetica", 10)
#                 p.drawString(margin + 10, y, info)
#                 y -= 16
#
#             y -= 30
#
#         # SKILLS SECTION
#         skills = Skill.objects.all()
#         if skills.exists():
#             if y < 150:
#                 p.showPage()
#                 y = height - 60
#
#             p.setFont("Helvetica-Bold", 16)
#             p.setFillColorRGB(0.2, 0.4, 0.6)
#             p.drawString(margin, y, "Texnik Ko'nikmalar")
#             p.setFillColorRGB(0, 0, 0)
#             y -= 28
#
#             for skill in skills:
#                 if y < 80:
#                     p.showPage()
#                     y = height - 60
#                     p.setFont("Helvetica-Bold", 11)
#
#                 p.setFont("Helvetica-Bold", 11)
#                 p.drawString(margin + 20, y, f"{skill.name} - {skill.percentage}%")
#                 y -= 18
#
#                 bar_max_width = 250
#                 bar_width = (skill.percentage / 100) * bar_max_width
#
#                 p.setFillColorRGB(0.85, 0.85, 0.85)
#                 p.rect(margin + 20, y - 8, bar_max_width, 10, fill=1, stroke=0)
#
#                 p.setFillColorRGB(0.2, 0.6, 0.3)
#                 p.rect(margin + 20, y - 8, bar_width, 10, fill=1, stroke=0)
#
#                 p.setFillColorRGB(0, 0, 0)
#                 y -= 25
#
#             y -= 10
#
#         # EXPERIENCE SECTION (Ish tajribasi)
#         try:
#             work_experiences = Experience.objects.filter(experience_type='work')
#             if work_experiences.exists():
#                 if y < 150:
#                     p.showPage()
#                     y = height - 60
#
#                 p.setFont("Helvetica-Bold", 16)
#                 p.setFillColorRGB(0.2, 0.4, 0.6)
#                 p.drawString(margin, y, "Ish Tajribasi")
#                 p.setFillColorRGB(0, 0, 0)
#                 y -= 28
#
#                 for work in work_experiences:
#                     if y < 100:
#                         p.showPage()
#                         y = height - 60
#
#                     # Title and company
#                     p.setFont("Helvetica-Bold", 12)
#                     company_text = f"{work.title}"
#                     if work.company:
#                         company_text += f" - {work.company}"
#                     p.drawString(margin + 20, y, company_text)
#                     y -= 20
#
#                     # Date
#                     p.setFont("Helvetica-Oblique", 10)
#                     date_text = f"{work.start_date}"
#                     if work.current:
#                         date_text += " - Hozirgacha"
#                     elif work.end_date:
#                         date_text += f" - {work.end_date}"
#                     p.drawString(margin + 20, y, date_text)
#                     y -= 18
#
#                     # Description
#                     if work.description:
#                         p.setFont("Helvetica", 10)
#                         lines = wrap_text(work.description, 80)
#                         for line in lines:
#                             if y < 60:
#                                 p.showPage()
#                                 y = height - 60
#                                 p.setFont("Helvetica", 10)
#                             p.drawString(margin + 20, y, line)
#                             y -= 14
#
#                     y -= 12
#         except Exception as e:
#             print(f"Experience section xatosi: {str(e)}")
#
#         # EDUCATION SECTION
#         try:
#             educations = Experience.objects.filter(experience_type='education')
#             if educations.exists():
#                 if y < 150:
#                     p.showPage()
#                     y = height - 60
#
#                 p.setFont("Helvetica-Bold", 16)
#                 p.setFillColorRGB(0.2, 0.4, 0.6)
#                 p.drawString(margin, y, "Ta'lim")
#                 p.setFillColorRGB(0, 0, 0)
#                 y -= 28
#
#                 for edu in educations:
#                     if y < 100:
#                         p.showPage()
#                         y = height - 60
#
#                     p.setFont("Helvetica-Bold", 12)
#                     edu_title = f"{edu.title}"
#                     if edu.company:
#                         edu_title += f" - {edu.company}"
#                     p.drawString(margin + 20, y, edu_title)
#                     y -= 20
#
#                     p.setFont("Helvetica-Oblique", 10)
#                     date_text = f"{edu.start_date}"
#                     if edu.current:
#                         date_text += " - Hozirgacha"
#                     elif edu.end_date:
#                         date_text += f" - {edu.end_date}"
#                     p.drawString(margin + 20, y, date_text)
#                     y -= 18
#
#                     if edu.description:
#                         p.setFont("Helvetica", 10)
#                         lines = wrap_text(edu.description, 80)
#                         for line in lines:
#                             if y < 60:
#                                 p.showPage()
#                                 y = height - 60
#                                 p.setFont("Helvetica", 10)
#                             p.drawString(margin + 20, y, line)
#                             y -= 14
#
#                     y -= 12
#         except Exception as e:
#             print(f"Education section xatosi: {str(e)}")
#
#         # SERVICES SECTION
#         services = Service.objects.filter(is_active=True)
#         if services.exists():
#             if y < 150:
#                 p.showPage()
#                 y = height - 60
#
#             p.setFont("Helvetica-Bold", 16)
#             p.setFillColorRGB(0.2, 0.4, 0.6)
#             p.drawString(margin, y, "Xizmatlar")
#             p.setFillColorRGB(0, 0, 0)
#             y -= 28
#
#             for service in services:
#                 if y < 100:
#                     p.showPage()
#                     y = height - 60
#
#                 p.setFont("Helvetica-Bold", 12)
#                 p.drawString(margin + 20, y, service.title)
#                 y -= 18
#
#                 if service.description:
#                     p.setFont("Helvetica", 10)
#                     lines = wrap_text(service.description, 85)
#                     for line in lines:
#                         if y < 60:
#                             p.showPage()
#                             y = height - 60
#                             p.setFont("Helvetica", 10)
#                         p.drawString(margin + 20, y, line)
#                         y -= 14
#
#                 y -= 12
#
#         # SOCIAL LINKS
#         if y < 150:
#             p.showPage()
#             y = height - 60
#
#         p.setFont("Helvetica-Bold", 16)
#         p.setFillColorRGB(0.2, 0.4, 0.6)
#         p.drawString(margin, y, "Ijtimoiy Tarmoqlar")
#         p.setFillColorRGB(0, 0, 0)
#         y -= 28
#
#         if profile:
#             social_links = []
#             if profile.linkedin:
#                 social_links.append(f"LinkedIn: {profile.linkedin}")
#             if profile.github:
#                 social_links.append(f"GitHub: {profile.github}")
#             if profile.leetcode:
#                 social_links.append(f"LeetCode: {profile.leetcode}")
#             if profile.gmail:
#                 social_links.append(f"Gmail: {profile.gmail}")
#
#             p.setFont("Helvetica", 10)
#             for link in social_links:
#                 if y < 60:
#                     p.showPage()
#                     y = height - 60
#                     p.setFont("Helvetica", 10)
#                 p.drawString(margin + 20, y, link)
#                 y -= 16
#
#         # PDF tugadi
#         p.showPage()
#         p.save()
#         buffer.seek(0)
#
#         # Response qaytarish
#         if profile:
#             import re
#             safe_name = re.sub(r'[^\w\s-]', '', profile.full_name).strip()
#             safe_name = re.sub(r'[-\s]+', '_', safe_name)
#             filename = f"{safe_name}_CV.pdf" if safe_name else "Resume_CV.pdf"
#         else:
#             filename = "Resume_CV.pdf"
#
#         response = HttpResponse(buffer, content_type="application/pdf")
#         response['Content-Disposition'] = f'attachment; filename="{filename}"'
#
#         print(f"✅ PDF muvaffaqiyatli yaratildi: {filename}")
#         return response
#
#     except Exception as e:
#         print(f"❌ PDF yaratishda xatolik: {str(e)}")
#         traceback.print_exc()
#
#         return JsonResponse({
#             'success': False,
#             'error': f'PDF yaratishda xatolik: {str(e)}',
#             'debug_info': 'Iltimos, server loglarini tekshiring'
#         }, status=500)
#


@csrf_exempt
@require_POST
def download_resume(request):
    """
    reCAPTCHA bilan PDF yuklash
    """
    print("\n" + "=" * 50)
    print("PDF yuklash so'rovi qabul qilindi (reCAPTCHA bilan)")

    # 1. Token olish
    token = None

    # JSON body dan olish
    if request.content_type == 'application/json' and request.body:
        try:
            data = json.loads(request.body)
            token = data.get('g-recaptcha-response')
            if not token:
                token = data.get('token')
            print("JSON body dan token olingan")
        except Exception as e:
            print(f"JSON parse xatosi: {e}")
            return JsonResponse({
                'success': False,
                'error': 'Noto\'g\'ri so\'rov formati.'
            }, status=400)

    # POST form dan olish
    if not token and request.method == 'POST':
        token = request.POST.get('g-recaptcha-response')
        if token:
            print("POST form dan token olingan")

    print(f"Token mavjud: {'Ha' if token else 'Yo\'q'}")

    if not token:
        return JsonResponse({
            'success': False,
            'error': 'reCAPTCHA token topilmadi. Iltimos, qaytadan urinib ko\'ring.'
        }, status=400)

    # 2. reCAPTCHA tekshirish
    try:
        print("reCAPTCHA tekshirilmoqda...")
        recaptcha_url = 'https://www.google.com/recaptcha/api/siteverify'
        recaptcha_data = {
            'secret': settings.RECAPTCHA_SECRET_KEY,
            'response': token
        }

        response = requests.post(recaptcha_url, data=recaptcha_data, timeout=10)
        result = response.json()

        print(f"reCAPTCHA natijasi: {result}")

        if not result.get('success', False):
            error_codes = result.get('error-codes', [])
            error_message = 'Robot tekshiruvi muvaffaqiyatsiz.'

            if 'missing-input-secret' in error_codes:
                error_message = 'Server sozlamalarida xato.'
            elif 'invalid-input-secret' in error_codes:
                error_message = 'Server sozlamalarida xato.'
            elif 'missing-input-response' in error_codes:
                error_message = 'Token topilmadi.'
            elif 'invalid-input-response' in error_codes:
                error_message = 'Yaroqsiz token.'
            elif 'timeout-or-duplicate' in error_codes:
                error_message = 'Token muddati tugagan.'

            return JsonResponse({
                'success': False,
                'error': error_message,
                'error_codes': error_codes
            }, status=400)

    except Exception as e:
        print(f"reCAPTCHA tekshirishda xato: {str(e)}")
        return JsonResponse({
            'success': False,
            'error': 'Tekshirishda xatolik yuz berdi. Iltimos, qaytadan urinib ko\'ring.'
        }, status=500)

    print(f"reCAPTCHA muvaffaqiyatli! PDF yaratish boshlandi...")

    # 3. PDF yaratish (sizning funksiyangiz)
    try:
        # Faqat aktiv profile olish
        profile = Profile.objects.filter(is_active=True).first()

        if not profile:
            return JsonResponse({
                'success': False,
                'error': 'Profile topilmadi.'
            }, status=404)

        # Profile image uchun path
        if profile and profile.profile_image:
            profile_image_path = os.path.join(settings.MEDIA_ROOT, str(profile.profile_image))
        else:
            profile_image_path = None

        # Ma'lumotlarni olish
        experiences = Experience.objects.all().order_by('order', '-start_date')
        work_experiences = experiences.filter(experience_type='work')
        educations = experiences.filter(experience_type='education')

        # Skilllarni olish (category asosida)
        technical_skills = Skill.objects.filter(
            category='technical'
        ).order_by('-percentage')

        soft_skills = Skill.objects.filter(
            category='soft'
        ).order_by('-percentage')

        # Servicelar
        services = Service.objects.filter(is_active=True).order_by('order')

        # Portfolio items
        portfolio_items = PortfolioItem.objects.all().order_by('order', '-date_created')[:6]

        # Contact info
        contact_info = ContactInfo.objects.filter(is_active=True).first()

        # Social links list
        social_links = []
        if profile.linkedin:
            social_links.append({
                'platform': 'LinkedIn',
                'url': profile.linkedin,
                'icon': 'bi-linkedin'
            })
        if profile.github:
            social_links.append({
                'platform': 'GitHub',
                'url': profile.github,
                'icon': 'bi-github'
            })
        if profile.leetcode:
            social_links.append({
                'platform': 'LeetCode',
                'url': profile.leetcode,
                'icon': 'bi-code-square'
            })
        if profile.email:
            social_links.append({
                'platform': 'Email',
                'url': f"mailto:{profile.email}",
                'icon': 'bi-envelope'
            })
        elif profile.gmail:
            social_links.append({
                'platform': 'Gmail',
                'url': f"mailto:{profile.gmail}",
                'icon': 'bi-google'
            })

        # Contact info list
        contact_details = []
        if profile.phone:
            contact_details.append({
                'type': 'phone',
                'label': 'Telefon',
                'value': profile.phone,
                'icon': 'bi-phone'
            })
        if profile.email:
            contact_details.append({
                'type': 'email',
                'label': 'Email',
                'value': profile.email,
                'icon': 'bi-envelope'
            })
        if profile.city:
            contact_details.append({
                'type': 'location',
                'label': 'Manzil',
                'value': profile.city,
                'icon': 'bi-geo-alt'
            })
        if profile.website:
            contact_details.append({
                'type': 'website',
                'label': 'Vebsayt',
                'value': profile.website,
                'icon': 'bi-globe'
            })

        # Template context
        context = {
            'profile': profile,
            'profile_image_path': profile_image_path,
            'work_experiences': work_experiences,
            'educations': educations,
            'experiences': experiences,
            'technical_skills': technical_skills,
            'soft_skills': soft_skills,
            'services': services,
            'portfolio_items': portfolio_items,
            'contact_info': contact_info,
            'social_links': social_links,
            'contact_details': contact_details,
            'age': profile.age if profile.age else '',
            'degree': profile.degree if profile.degree else '',
            'freelance_status': 'Mavjud' if profile.freelance_available else 'Mavjud emas',
        }

        # HTML template render qilish
        html_string = render_to_string('rezume.html', context)

        # WeasyPrint bilan PDF yaratish
        html = HTML(
            string=html_string,
            base_url=request.build_absolute_uri('/')
        )

        pdf = html.write_pdf()

        # Response yaratish
        response = HttpResponse(pdf, content_type='application/pdf')

        # Fayl nomi
        safe_name = re.sub(r'[^\w\s-]', '', profile.full_name).strip()
        safe_name = re.sub(r'[-\s]+', '_', safe_name)
        filename = f"{safe_name}_Resume.pdf" if safe_name else "Resume.pdf"

        # Har doim download qilish (reCAPTCHA orqali)
        response['Content-Disposition'] = f'attachment; filename="{filename}"'

        print(f"✅ PDF muvaffaqiyatli yaratildi: {filename}")
        return response

    except Exception as e:
        print(f"❌ PDF yaratishda xatolik: {str(e)}")
        import traceback
        traceback.print_exc()

        return JsonResponse({
            'success': False,
            'error': f'PDF yaratishda xatolik yuz berdi: {str(e)}'
        }, status=500)