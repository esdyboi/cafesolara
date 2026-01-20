from django.urls import path
from .views import (
    HomePageView,
    AboutPageView,
    MenuPageView,
    DetailsPageView,
    login_view,
    logout_view,
    register_view,
    add_product_view
)

urlpatterns = [
    path('', HomePageView.as_view(), name='home'),
    path('about/', AboutPageView.as_view(), name='about'),
    path('menu/', MenuPageView.as_view(), name='menu'),
    path('details/', DetailsPageView.as_view(), name='details'),

    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('register/', register_view, name='register'),
    path('add-product/', add_product_view, name='add_product'),

]
