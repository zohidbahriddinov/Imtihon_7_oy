from django.contrib import admin
from .models import *
# Register your models here.
from .forms import *
@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'title', 'email', 'city', 'is_active' , 'age' , 'degree')
    list_filter = ('is_active', 'city')
    search_fields = ('full_name', 'title', 'email')
    fieldsets = (
        ('Asosiy ma\'lumotlar', {
            'fields': ('full_name', 'title', 'short_bio', 'detailed_bio', 'profile_image' , 'age', 'degree' , 'freelance_available')
        }),
        ('Shaxsiy ma\'lumotlar', {
            'fields': ('birth_date', 'website', 'phone', 'city', 'email',  'resume_file')
        }),
        ('Ijtimoiy tarmoqlar', {
            'fields': ('linkedin', 'github', 'leetcode', 'gmail')
        }),
        ('Hero bo\'limi', {
            'fields': ('hero_background', 'hero_title', 'hero_subtitles')
        }),
        ('Holat', {
            'fields': ('is_active',)
        }),
    )
    
@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'percentage', 'category', 'order')
    list_editable = ('percentage', 'category', 'order')
    list_filter = ('category',)
    search_fields = ('name',)

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'icon_class', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('title', 'description')

@admin.register(PortfolioCategory)
class PortfolioCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'filter_name', 'order')
    list_editable = ('filter_name', 'order')
    search_fields = ('name',)

@admin.register(PortfolioItem)
class PortfolioItemAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'date_created', 'is_featured', 'order']
    list_filter = ['category', 'is_featured', 'date_created']
    search_fields = ['title', 'short_description', 'detailed_description']
    list_editable = ['order', 'is_featured']
    fieldsets = (
        ('Asosiy ma\'lumotlar', {
            'fields': ('title', 'category', 'short_description', 'detailed_description')
        }),
        ('Media', {
            'fields': ('image',)
        }),
        ('Havolalar', {
            'fields': ('github_link', 'live_demo_link', 'technologies_used')
        }),
        ('Tartib va holat', {
            'fields': ('order', 'is_featured', 'date_created')
        }),
    )

@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ('title', 'company', 'experience_type', 'start_date', 'end_date', 'current')
    list_filter = ('experience_type', 'current')
    search_fields = ('title', 'company', 'description')
    date_hierarchy = 'start_date'


# @admin.register(ContactInfo)
# class ContactInfoAdmin(admin.ModelAdmin):
#     list_display = ('address', 'phone', 'email', 'is_active')
#     list_editable = ('is_active',)

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at', 'is_read')
    list_filter = ('is_read', 'created_at')
    search_fields = ('name', 'email', 'subject', 'message')
    readonly_fields = ('name', 'email', 'subject', 'message', 'created_at')
    
    def has_add_permission(self, request):
        return False


class ContactInfoAdmin(admin.ModelAdmin):
    form = ContactInfoForm_1

    def save_model(self, request, obj, form, change):
        # Phone maydoni bo'sh bo'lsa, uni None qilish
        if 'phone' in form.cleaned_data and not form.cleaned_data['phone']:
            obj.phone = None
        super().save_model(request, obj, form, change)


admin.site.register(ContactInfo, ContactInfoAdmin)