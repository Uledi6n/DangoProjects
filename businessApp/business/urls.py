
from django.urls import path,include
from . import views
from django.contrib.auth import views as auth_view
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("", views.login, name="login"),
    path("signup/", views.businessman_register, name="signup"),
    path("product/", views.dashboard, name="product"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("password-reset/", views.business_password_reset, name="business_password_reset"),
    path("logout/",views.logout,name="logout"),
    path("product/<int:pk>/update/", views.update_product, name="update_product"),
    
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)