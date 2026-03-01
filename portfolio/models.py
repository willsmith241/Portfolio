from django.db import models

class Skill(models.Model):
    name = models.CharField(max_length=100)
    proficiency = models.IntegerField(help_text="Proficiency level (0-100)")
    
    def __str__(self):
        return self.name

class Hobby(models.Model):
    name = models.CharField(max_length=100)
    icon = models.CharField(max_length=50, help_text="Font Awesome icon class")
    
    def __str__(self):
        return self.name

class PortfolioItem(models.Model):
    CATEGORY_CHOICES = [
        ('poster', 'Graphic Design'),
        ('branding', 'branding'),
        ('magzin', 'Magazine / Comic'),
    ]
    
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='portfolio/',blank=True, null=True)
    pdf = models.FileField(upload_to="portfolio/pdfs/", blank=True, null=True)  # PDF File
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    date_created = models.DateField(null=True, blank=True)
    
    # For video projects
    video_url = models.URLField(blank=True, null=True)
    video_file = models.FileField(upload_to='videos/%y', blank=True, null=True)

    
    # For Python projects
    project_url = models.URLField(blank=True, null=True, help_text="GitHub or live project URL")
    
    def __str__(self):
        return self.title

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    date_sent = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Message from {self.name} on {self.date_sent.strftime('%Y-%m-%d')}"
