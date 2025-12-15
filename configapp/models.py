from django.db import models
from django.utils import timezone
from django.core.validators import MaxValueValidator, MinValueValidator


class Profile(models.Model):
    full_name = models.CharField(max_length=1000)
    title = models.CharField(max_length=1000)
    short_bio = models.CharField(max_length=10000, blank=True, null=True)
    detailed_bio = models.TextField()
    profile_image = models.ImageField(upload_to='profile_images/', blank=True, null=True)
    birth_date = models.DateField(blank=True, null=True)
    website = models.URLField(max_length=200, blank=True)
    phone = models.CharField(max_length=20)
    city = models.CharField(max_length=100)
    email = models.EmailField(blank=True, null=True)
    degree = models.CharField(max_length=100, blank=True, null=True)
    age = models.IntegerField(blank=True, null=True)
    freelance_available = models.BooleanField(default=True)
    resume_file = models.FileField(upload_to='resumes/', blank=True, null=True)
 
    linkedin = models.URLField(blank=True)
    github = models.URLField(blank=True)
    leetcode = models.URLField(blank=True)
    gmail = models.EmailField(blank=True) 
 
    hero_background = models.ImageField(upload_to='hero/', blank=True, null=True)
    hero_title = models.CharField(max_length=100, blank=True)
    hero_subtitles = models.TextField(help_text="Herotda ko'rinadigan kasblar. Har birini vergul bilan ajrating")
    
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.full_name
    
    def get_subtitles_list(self):
        if self.hero_subtitles:
            return [subtitle.strip() for subtitle in self.hero_subtitles.split(',')]
        return ['Designer', 'Developer', 'Freelancer', 'Photographer']

class Skill(models.Model):
    name = models.CharField(max_length=100)
    percentage = models.IntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(100)]
    )
    category = models.CharField(max_length=50, default='technical', 
                               choices=[('technical', 'Technical'), ('soft', 'Soft Skills')])
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order', 'name']
    
    def __str__(self):
        return f"{self.name} ({self.percentage}%)"

class Service(models.Model):
    icon_class = models.CharField(max_length=50, help_text="Bootstrap icon class. Masalan: bi bi-briefcase")
    title = models.CharField(max_length=200)
    description = models.TextField()
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['order', 'title']
    
    def __str__(self):
        return self.title

class PortfolioCategory(models.Model):
    name = models.CharField(max_length=100)
    filter_name = models.CharField(max_length=50, help_text="Isotope filter uchun class nomi")
    order = models.IntegerField(default=0)
    
    class Meta:
        verbose_name_plural = "Portfolio Categories"
        ordering = ['order', 'name']
    
    def __str__(self):
        return self.name

class PortfolioItem(models.Model):
    category = models.ForeignKey(PortfolioCategory, on_delete=models.CASCADE, related_name='items')
    title = models.CharField(max_length=200)
    short_description = models.CharField(max_length=200)
    detailed_description = models.TextField(blank=True)
    image = models.ImageField(upload_to='portfolio/', blank=True, null=True)
    date_created = models.DateField(default=timezone.now)
    order = models.IntegerField(default=0)
    is_featured = models.BooleanField(default=False)
    
    github_link = models.URLField(blank=True, verbose_name="GitHub Repository Link")
    live_demo_link = models.URLField(blank=True, verbose_name="Live Demo Link")
    technologies_used = models.CharField(max_length=300, blank=True, 
                                         help_text="Foydalanilgan texnologiyalar (vergul bilan ajratilgan)")
    
    class Meta:
        ordering = ['order', '-date_created']
    
    def __str__(self):
        return self.title
    
    def get_technologies_list(self):
        """Texnologiyalarni ro'yxat ko'rinishida qaytaradi"""
        if self.technologies_used:
            return [tech.strip() for tech in self.technologies_used.split(',')]
        return []

class Experience(models.Model):
    EXPERIENCE_TYPE = [
        ('work', 'Ish Tajribasi'),
        ('education', "Ta'lim"),
        ('summary', 'Qisqacha ma\'lumot'),
    ]
    
    experience_type = models.CharField(max_length=20, choices=EXPERIENCE_TYPE)
    title = models.CharField(max_length=200)
    company = models.CharField(max_length=200, blank=True)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    current = models.BooleanField(default=False)
    description = models.TextField()
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order', '-start_date']
    
    def __str__(self):
        return f"{self.title} - {self.company if self.company else ''}"

class ContactInfo(models.Model):
    address = models.TextField()
    phone = models.CharField(
        max_length=20,
        verbose_name="Telefon raqami",
        blank=True,
        null=True,
        help_text="+998 XX XXX XX XX formatida"
    )
    email = models.EmailField()
    map_embed_code = models.TextField(help_text="Google Maps embed kodi")
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return "Contact Information"

class ContactMessage(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} - {self.subject}"
    
