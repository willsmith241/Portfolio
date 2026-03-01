from django.contrib import admin
from .models import Skill, Hobby, PortfolioItem, ContactMessage

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'proficiency')

@admin.register(Hobby)
class HobbyAdmin(admin.ModelAdmin):
    list_display = ('name', 'icon')

@admin.register(PortfolioItem)
class PortfolioItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'date_created')
    list_filter = ('category', 'date_created')
    search_fields = ('title', 'description')

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'date_sent')
    list_filter = ('date_sent',)
    search_fields = ('name', 'email', 'message')
    readonly_fields = ('name', 'email', 'message', 'date_sent')
