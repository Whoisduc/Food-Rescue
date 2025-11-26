from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=20, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    profile_picture = models.ImageField(upload_to='profile_pictures/', blank=True, null=True)  # Field untuk foto profil

    def __str__(self):
        return f"Profile {self.user.username}"
    
class Donation(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='donations')
    name = models.CharField(max_length=255)
    types_of_help = models.TextField()
    location = models.CharField(max_length=255)
    date = models.DateField()
    image_path = models.CharField(max_length=255, blank=True, null=True)

class DonasiUang(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='donasi_uang')
    jumlah = models.PositiveIntegerField()
    metode_pembayaran = models.CharField(max_length=50)
    tujuan = models.CharField(max_length=255)
    tanggal = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Donasi {self.jumlah} oleh {self.user.username} pada {self.tanggal.date()}"
    
class DonationPoint(models.Model):
    name = models.CharField(max_length=255)
    address = models.CharField(max_length=255)
    phone = models.CharField(max_length=20, blank=True, null=True)
    operating_hours = models.CharField(max_length=100, blank=True, null=True)
    needed_help = models.TextField(blank=True, null=True)
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)

    def __str__(self):
        return self.name


# Otomatis buat Profile saat User dibuat
@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)

# Otomatis simpan Profile saat User disimpan
@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    instance.profile.save()
