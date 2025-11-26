from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .forms import ProfileForm
from .models import Donation, DonasiUang, DonationPoint
from datetime import datetime

def home(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'landing.html')

def register_view(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=email).exists():
            context = {'error': 'Email sudah terdaftar.'}
            return render(request, 'register.html', context)

        user = User.objects.create_user(username=email, email=email, password=password, first_name=name)
        user.save()

        user = authenticate(request, username=email, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            context = {'error': 'Gagal registrasi, silakan coba lagi.'}
            return render(request, 'register.html', context)
    else:
        if request.user.is_authenticated:
            return redirect('dashboard')
        return render(request, 'register.html')

def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        user = authenticate(request, username=email, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            context = {'error': 'Email atau password salah.'}
            return render(request, 'login.html', context)
    else:
        if request.user.is_authenticated:
            return redirect('dashboard')
        return render(request, 'login.html')

@login_required(login_url='login')
def dashboard_view(request):
    donasi_makanan = Donation.objects.filter(user=request.user).order_by('-date')
    lokasi_terlayani_count = DonationPoint.objects.count()
    context = {
        'donasi_makanan': donasi_makanan,
        'lokasi_terlayani_count': lokasi_terlayani_count,
    }
    return render(request, 'dashboard.html', context)

@login_required
def logout_view(request):
    logout(request)
    return redirect('login')

@login_required(login_url='login')
def profile_view(request):
    donasi_makanan = request.user.donations.all().order_by('-date')
    donasi_uang = request.user.donasi_uang.all().order_by('-tanggal')
    return render(request, 'profile.html', {
        'donasi_makanan': donasi_makanan,
        'donasi_uang': donasi_uang,
    })

@login_required(login_url='login')
def edit_profile(request):
    profile = request.user.profile  # Ambil profil pengguna yang sedang login
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)  # Pastikan request.FILES ditambahkan
        if form.is_valid():
            form.save()
            return redirect('profile')  # Redirect ke halaman profil setelah menyimpan perubahan
    else:
        form = ProfileForm(instance=profile)
    
    return render(request, 'edit_profile.html', {'form': form})

@login_required(login_url='login')
def donasi_uang_view(request):
    donation_points = DonationPoint.objects.all()  # Ambil semua titik donasi dari DB

    if request.method == 'POST':
        jumlah = request.POST.get('donation_amount')
        metode = request.POST.get('payment_method')
        tujuan = request.POST.get('donation_purpose')

        # Validasi sederhana input form
        if not jumlah or not metode or not tujuan:
            context = {
                'donation_points': donation_points,
                'error': 'Semua kolom wajib diisi.'
            }
            return render(request, 'donasi_uang.html', context)

        try:
            jumlah_int = int(jumlah)
            if jumlah_int <= 0:
                raise ValueError()
        except ValueError:
            context = {
                'donation_points': donation_points,
                'error': 'Jumlah donasi harus berupa angka positif.'
            }
            return render(request, 'donasi_uang.html', context)

        # Simpan data donasi uang ke database
        DonasiUang.objects.create(
            user=request.user,
            jumlah=jumlah_int,
            metode_pembayaran=metode,
            tujuan=tujuan
        )

        # Redirect ke dashboard atau halaman sukses setelah donasi
        return redirect('dashboard')

    # Jika GET, tampilkan form donasi dengan daftar titik donasi
    return render(request, 'donasi_uang.html', {'donation_points': donation_points})

@login_required(login_url='login')
def donasi_makanan_view(request):
    donation_points = DonationPoint.objects.all()

    if request.method == 'POST':
        food_type = request.POST.get('food_type')
        quantity = request.POST.get('quantity')
        description = request.POST.get('description', '')
        expiry_date = request.POST.get('expiry_date')
        location_name = request.POST.get('location')
        delivery_method = request.POST.get('delivery_method')

        if not food_type or not quantity or not location_name or not delivery_method:
            context = {
                'error': 'Semua kolom wajib diisi kecuali deskripsi dan tanggal kedaluarsa.',
                'donation_points': donation_points,
            }
            return render(request, 'donasi_makanan.html', context)

        # Simpan data donasi makanan
        Donation.objects.create(
            user=request.user,
            name=food_type,
            types_of_help=description,
            location=location_name,
            date=datetime.now().date(),
            image_path=''  # Optional: bisa isi sesuai kebutuhan
        )
        return redirect('dashboard')

    return render(request, 'donasi_makanan.html', {'donation_points': donation_points})

@login_required(login_url='login')
def social_connect(request):
    # nanti isi sesuai kebutuhan, sementara render template dummy
    return render(request, 'social_connect.html')


@login_required(login_url='login')
def donasi(request):
    return render(request, 'donasi_makanan.html')

def denah(request):
    donation_points = DonationPoint.objects.all()
    return render(request, 'denah.html', {'donation_points': donation_points})

def denah_view(request):
    donation_points = DonationPoint.objects.all()
    return render(request, 'denah.html', {'donation_points': donation_points})

def pola(request):
    return render(request, 'pola.html')

def tips(request):
    return render(request, 'tips.html')

def rumah_view(request):
    return render(request, 'rumah.html')

def kantor_view(request):
    return render(request, 'kantor.html')


