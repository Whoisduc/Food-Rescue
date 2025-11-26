from django.contrib import admin
from .models import Profile, DonasiUang, Donation, DonationPoint

admin.site.register(Profile)
admin.site.register(Donation)
admin.site.register(DonasiUang)

@admin.register(DonationPoint)
class DonationPointAdmin(admin.ModelAdmin):
    list_display = ('name', 'address', 'phone', 'operating_hours')
    search_fields = ('name', 'address')