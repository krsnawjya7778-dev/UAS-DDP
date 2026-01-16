from django.shortcuts import render, redirect
from django.contrib import messages 
from .models import Menu, Transaksi, DetailTransaksi
from django.contrib.auth import authenticate, login, logout # Tambahkan import ini
from django.contrib.auth.decorators import login_required # Untuk proteksi halaman

# 1. Halaman Utama (Kasir)
def index(request):
    menus = Menu.objects.all()

    if request.method == 'POST':
        transaksi_baru = Transaksi.objects.create()
        total_belanja = 0
        ada_pembelian = False

        # Loop semua menu untuk cek input user
        for menu in menus:
            jumlah = request.POST.get(f'menu_{menu.id}')
            
            # Cek validasi jumlah
            if jumlah and int(jumlah) > 0:
                jumlah = int(jumlah)
                subtotal = menu.harga * jumlah
                total_belanja += subtotal
                
                DetailTransaksi.objects.create(
                    transaksi=transaksi_baru,
                    menu=menu,
                    jumlah=jumlah,
                    subtotal=subtotal
                )
                ada_pembelian = True

        if ada_pembelian:
            transaksi_baru.total_bayar = total_belanja
            transaksi_baru.save()
            # Notifikasi Sukses
            messages.success(request, f"✅ Transaksi Berhasil! Total Bayar: Rp {total_belanja}")
        else:
            transaksi_baru.delete()
            # Notifikasi Warning
            messages.warning(request, "⚠️ Kamu belum memilih menu apapun.")

        return redirect('index')

    return render(request, 'kasir/index.html', {'menus': menus})

# 2. Halaman Laporan (Opsional, buat liat history)
def laporan(request):
    transaksi = Transaksi.objects.all().order_by('-tanggal')
    return render(request, 'kasir/laporan.html', {'transaksi': transaksi})

# 3. Halaman About (INI TETAP ADA)
def about(request):
    return render(request, 'kasir/about.html')

def login_admin(request):
    if request.method == 'POST':
        user_val = request.POST.get('username')
        pass_val = request.POST.get('password')
        user = authenticate(request, username=user_val, password=pass_val)
        
        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome back, {user.username}!")
            return redirect('index')
        else:
            messages.error(request, "Invalid Credentials!")
            
    return render(request, 'kasir/loginadmin.html')

def logout_admin(request):
    logout(request)
    return redirect('index')