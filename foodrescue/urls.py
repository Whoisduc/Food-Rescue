from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register_view, name='register'),
    path('profile/', views.profile_view, name='profile'),
    path('social-connect/', views.social_connect, name='social_connect'),
    path('edit-profile/', views.edit_profile, name='edit_profile'),
    path('donasi-makanan/', views.donasi_makanan_view, name='donasi_makanan'),
    path('donasi-uang/', views.donasi_uang_view, name='donasi_uang'),
    path('denah/', views.denah, name='denah'),
    path('pola/', views.pola, name='pola'),
    path('tips/', views.tips, name='tips'),
    path('rumah/', views.rumah_view, name='rumah'),
    path('kantor/', views.kantor_view, name='kantor'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)