from django.urls import path
from django.contrib.auth import views as auth_views
from Accounts.views import create_account,user_login,custom_logout_view,user_profile,admin_dashbord,check_email_availability



urlpatterns = [
    path('create/', create_account, name='account'),
    path('login/',user_login,name='login'),
    path('logout/',custom_logout_view,name='logout'),
    path('profile/', user_profile, name='profile'),
    path('admin_dashbord/', admin_dashbord, name='admin_dashbord'),
    path("check_email_availability", check_email_availability,name="check_email_availability"),
        # Forgot password
    path('password_reset/', auth_views.PasswordResetView.as_view(), name='password_reset'),
    path('password_reset/done/', auth_views.PasswordResetDoneView.as_view(), name='password_reset_done'),
    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(), name='password_reset_confirm'),
    path('reset/done/', auth_views.PasswordResetCompleteView.as_view(), name='password_reset_complete'),


]
