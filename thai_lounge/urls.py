from django.contrib import admin
from django.urls import path, include
from treatments import views

urlpatterns = [
    path('', views.home, name='home'),
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('accounts/', include('django.contrib.auth.urls')),
    path('treatments/', include('treatments.urls')),
    path('bookings/', include('bookings.urls')),
    path('payments/', include('payments.urls')),
]
