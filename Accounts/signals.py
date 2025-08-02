from django.db.models.signals import post_save,pre_save
from django.dispatch import receiver
from django.core.mail import send_mail 
from .models import CustomUser
from django.template.loader import render_to_string
from django.conf import settings
from allauth.socialaccount.signals import social_account_added, social_account_updated
from allauth.account.signals import user_logged_in
from allauth.socialaccount.models import SocialAccount
from django.contrib.auth import get_user_model

User = get_user_model()

@receiver(user_logged_in)
def populate_user_social_data(request, user, **kwargs):
    try:
        social = SocialAccount.objects.get(user=user)
        data = social.extra_data

        # Detect provider
        provider = social.provider

        # Google example
        if provider == 'google':
            user.email = data.get('email')
            user.full_name = data.get('name')
            user.profile_pic = data.get('picture')

        # GitHub example
        elif provider == 'github':
            user.email = data.get('email')
            user.full_name = data.get('name') or data.get('login')
            user.profile_pic = data.get('avatar_url')

        # Facebook example
        elif provider == 'facebook':
            user.email = data.get('email')
            user.full_name = data.get('name')
            user.profile_pic = f"https://graph.facebook.com/{data.get('id')}/picture?type=large"

        user.save()

    except SocialAccount.DoesNotExist:
        pass

@receiver(post_save,sender=CustomUser)
def  send_email(sender,instance,created,**kwargs):
    if created:
        subject="Welcome to Kigali trends"
        message=render_to_string('email/welcome.html',{'user':instance})
        from_email = settings.EMAIL_HOST_USER
        to=instance.email
        send_mail(subject,'',from_email,[to],html_message=message)
    
    