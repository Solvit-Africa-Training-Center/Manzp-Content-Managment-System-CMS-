from django.contrib import admin
from django.urls import path,include
from django.conf import settings
from django.conf.urls.static import static
from Accounts.views import CustomLoginView

urlpatterns = [
    path('admin/', admin.site.urls,name='admin'),
    path('',include('Blog.urls')),
    path('usr/',include('Accounts.urls')),
    path('accounts/login/', CustomLoginView.as_view(), name='account_login'),
    path('accounts/',include('allauth.urls')),
    
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
