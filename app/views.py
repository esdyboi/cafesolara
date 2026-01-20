from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views.generic import TemplateView

from .models import Customer, Product  # idinagdag Product para sa Create feature


# ======================
# AUTH VIEWS
# ======================

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password')

    return render(request, 'app/login.html')


def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        phone = request.POST.get('phone')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return redirect('register')

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        Customer.objects.create(
            user=user,
            phone=phone
        )

        login(request, user)
        return redirect('home')

    return render(request, 'app/register.html')


def logout_view(request):
    logout(request)
    return redirect('home')


# ======================
# PAGE VIEWS
# ======================

class HomePageView(TemplateView):
    template_name = 'app/home.html'


class AboutPageView(TemplateView):
    template_name = 'app/about.html'


class MenuPageView(TemplateView):
    template_name = 'app/menu.html'

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')
        return super().dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Dynamic menu: lahat ng products galing database
        context['products'] = Product.objects.all().order_by('name')
        return context


class DetailsPageView(TemplateView):
    template_name = 'app/details.html'

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')
        return super().dispatch(request, *args, **kwargs)


# ======================
# OPTIONAL CREATE PRODUCT VIEW
# ======================

@login_required
def add_product_view(request):
    """
    View para mag-add ng bagong product sa Cafesolara.
    Gumagamit ng POST request para i-save sa database.
    """
    if request.method == 'POST':
        name = request.POST.get('name')
        price = request.POST.get('price')
        description = request.POST.get('description')
        image = request.FILES.get('image')  # optional kung may image upload

        Product.objects.create(
            name=name,
            price=price,
            description=description,
            image=image
        )

        return redirect('menu')

    return render(request, 'app/add_product.html')
