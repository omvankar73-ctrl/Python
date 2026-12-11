from django.contrib.auth.models import Group
from allauth.socialaccount.adapter import DefaultSocialAccountAdapter


class TenantSocialAccountAdapter(DefaultSocialAccountAdapter):
    def save_user(self, request, sociallogin, form=None):
        user = super().save_user(request, sociallogin, form)
        tenant_group, _created = Group.objects.get_or_create(name='Tenant')
        user.groups.add(tenant_group)
        return user
