from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Skill, Hobby, PortfolioItem, ContactMessage
from .forms import ContactForm
from .models import Skill, Hobby, PortfolioItem, ContactMessage
from .forms import SkillForm, HobbyForm, PortfolioForm
 

def home(request):
    return render(request, 'portfolio/home.html')

def about(request):
    skills = Skill.objects.all()
    hobbies = Hobby.objects.all()
    context = {
        'skills': skills,
        'hobbies': hobbies,
    }
    return render(request, 'portfolio/about.html', context)

def portfolio(request):
    category = request.GET.get('category', None)
    
    if category:
        items = PortfolioItem.objects.filter(category=category)
    else:
        items = PortfolioItem.objects.all()
    
    context = {
        'items': items,
        'current_category': category,
    }
    return render(request, 'portfolio/portfolio.html', context)

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your message has been sent successfully!')
            return redirect('contact')
    else:
        form = ContactForm()
    
    context = {
        'form': form,
    }
    return render(request, 'portfolio/contact.html', context)


#admin dashbord

# Dashboard Home
def admin_dashboard(request):
    skills = Skill.objects.count()
    hobbies = Hobby.objects.count()
    projects = PortfolioItem.objects.count()
    messages = ContactMessage.objects.count()
    return render(request, "admin/dashboard.html", {
        "skills": skills,
        "hobbies": hobbies,
        "projects": projects,
        "messages": messages,
    })

# ==== SKILLS CRUD ====
def skill_list(request):
    skills = Skill.objects.all()
    return render(request, "admin/skill_list.html", {"skills": skills})

def skill_add(request):
    if request.method == "POST":
        form = SkillForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("skill_list")
    else:
        form = SkillForm()
    return render(request, "admin/skill_form.html", {"form": form})

def skill_edit(request, id):
    skill = get_object_or_404(Skill, id=id)
    if request.method == "POST":
        form = SkillForm(request.POST, instance=skill)
        if form.is_valid():
            form.save()
            return redirect("skill_list")
    else:
        form = SkillForm(instance=skill)
    return render(request, "admin/skill_form.html", {"form": form})

def skill_delete(request, id):
    skill = get_object_or_404(Skill, id=id)
    skill.delete()
    return redirect("skill_list")

# ==== HOBBIES CRUD ====
def hobby_list(request):
    hobbies = Hobby.objects.all()
    return render(request, "admin/hobby_list.html", {"hobbies": hobbies})

def hobby_add(request):
    if request.method == "POST":
        form = HobbyForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("hobby_list")
    else:
        form = HobbyForm()
    return render(request, "admin/hobby_form.html", {"form": form})

def hobby_edit(request, id):
    hobby = get_object_or_404(Hobby, id=id)
    if request.method == "POST":
        form = HobbyForm(request.POST, instance=hobby)
        if form.is_valid():
            form.save()
            return redirect("hobby_list")
    else:
        form = HobbyForm(instance=hobby)
    return render(request, "admin/hobby_form.html", {"form": form})

def hobby_delete(request, id):
    hobby = get_object_or_404(Hobby, id=id)
    hobby.delete()
    return redirect("hobby_list")

# ==== PORTFOLIO CRUD ====
def portfolio_list(request):
    projects = PortfolioItem.objects.all()
    return render(request, "admin/portfolio_list.html", {"projects": projects})

def portfolio_add(request):
    if request.method == "POST":
        form = PortfolioForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("portfolio_list")
    else:
        form = PortfolioForm()
    return render(request, "admin/portfolio_form.html", {"form": form})

def portfolio_edit(request, id):
    project = get_object_or_404(PortfolioItem, id=id)
    if request.method == "POST":
        form = PortfolioForm(request.POST, request.FILES, instance=project)
        if form.is_valid():
            form.save()
            return redirect("portfolio_list")
    else:
        form = PortfolioForm(instance=project)
    return render(request, "admin/portfolio_form.html", {"form": form})

def portfolio_delete(request, id):
    project = get_object_or_404(PortfolioItem, id=id)
    project.delete()
    return redirect("portfolio_list")

# ==== CONTACT MESSAGES (read only) ====
def message_list(request):
    messages = ContactMessage.objects.all().order_by("-created_at")
    return render(request, "admin/message_list.html", {"messages": messages})


def portfolio_detail(request, id):
    item = get_object_or_404(PortfolioItem, id=id)
    return render(request, 'portfolio/portfolio_detail.html', {'item': item})
PASSWORD = 'smith241' 
def admin_login(request):

    if request.method == 'POST':
        password = request.POST.get('password')
        print("Submitted password:", password)

        if password == PASSWORD:
            print("✅ Password matched, redirecting...")
            return redirect ('admin_dashboard')
        
        else:
            print("❌ Wrong password, redirecting to login...")
            return redirect('admin_login')

    return render(request,'admin/admin_login.html')
