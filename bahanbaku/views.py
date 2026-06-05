from django.forms import BaseInlineFormSet, inlineformset_factory
from django.shortcuts import render, redirect
from django.db.models import Min, Sum
from django.db import transaction
from .forms import BarangForm, DetailPenjualanForm, PembeliForm, PenjualanForm
from .models import Barang, Pembeli, Penjualan
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponseNotAllowed, JsonResponse
from .models import Supplier, NamaHasilProduksi, Quality
from .forms import SupplierForm, NamaHasilProduksiForm, QualityForm
from django.shortcuts import render, redirect, get_object_or_404
from .models import BarangKeluar
from .forms import BarangKeluarForm,RegisterForm
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from decimal import Decimal
from django.contrib import messages
from django.db.models import Sum, Count
from django.db.models.functions import TruncMonth
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from django.contrib import messages
from .models import BarangMasuk, BarangKeluar, StokProsesProduksi, HasilProduksi,Penjualan
from .forms import BarangMasukForm, BarangKeluarForm, HasilProduksiForm
from django.shortcuts import get_object_or_404
from django.contrib import messages
from django.shortcuts import redirect, render
from .forms import HasilProduksiForm



def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            return render(request, 'bahanbaku/login.html', {'error': 'Username atau password salah'})
    return render(request, 'bahanbaku/login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

def register_user(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            return redirect('dashboard')  # ganti dengan halaman tujuan lo
    else:
        form = RegisterForm()
    return render(request, 'bahanbaku/register_user.html', {'form': form})
@login_required
def dashboard(request):
    from django.db.models import Sum
    from datetime import datetime, timedelta
    import calendar

    # Statistik umum
    total_barang_masuk = BarangMasuk.objects.aggregate(Sum('jumlah_pcs'))['jumlah_pcs__sum'] or 0
    total_barang_keluar = BarangKeluar.objects.aggregate(Sum('jumlah_pcs'))['jumlah_pcs__sum'] or 0
    total_hasil_produksi = HasilProduksi.objects.aggregate(Sum('pcs'))['pcs__sum'] or 0
    total_stok = total_barang_masuk - total_barang_keluar

    # Transaksi terbaru
    barang_masuk_terbaru = BarangMasuk.objects.select_related('barang', 'supplier').order_by('-tanggal')[:5]
    barang_keluar_terbaru = BarangKeluar.objects.select_related('barang').order_by('-tanggal')[:5]
    hasil_produksi_terbaru = HasilProduksi.objects.select_related('nama_barang').order_by('-tanggal')[:5]

    # Hitung 6 minggu terakhir
    today = datetime.today()
    start_date = today - timedelta(weeks=5)
    start_date = start_date - timedelta(days=start_date.weekday())  # ke Senin minggu itu
    weekly_labels = []

    weekly_barang_masuk = []
    weekly_barang_keluar = []
    weekly_hasil_produksi = []

    for i in range(6):
        week_start = start_date + timedelta(weeks=i)
        week_end = week_start + timedelta(days=6)

        label = f"Minggu {week_start.strftime('%d/%m')} - {week_end.strftime('%d/%m')}"
        weekly_labels.append(label)

        # Barang Masuk
        masuk = BarangMasuk.objects.filter(tanggal__range=[week_start, week_end]) \
            .aggregate(Sum('jumlah_pcs'))['jumlah_pcs__sum'] or 0
        weekly_barang_masuk.append(masuk)

        # Barang Keluar
        keluar = BarangKeluar.objects.filter(tanggal__range=[week_start, week_end]) \
            .aggregate(Sum('jumlah_pcs'))['jumlah_pcs__sum'] or 0
        weekly_barang_keluar.append(keluar)

        # Hasil Produksi
        hasil = HasilProduksi.objects.filter(tanggal__range=[week_start, week_end]) \
            .aggregate(Sum('pcs'))['pcs__sum'] or 0
        weekly_hasil_produksi.append(hasil)

    context = {
        'total_barang_masuk': total_barang_masuk,
        'total_barang_keluar': total_barang_keluar,
        'total_hasil_produksi': total_hasil_produksi,
        'total_stok': total_stok,
        'barang_masuk_terbaru': barang_masuk_terbaru,
        'barang_keluar_terbaru': barang_keluar_terbaru,
        'hasil_produksi_terbaru': hasil_produksi_terbaru,
        'weekly_barang_masuk': weekly_barang_masuk,
        'weekly_barang_keluar': weekly_barang_keluar,
        'weekly_hasil_produksi': weekly_hasil_produksi,
        'weekly_labels': weekly_labels,
    }
    return render(request, 'bahanbaku/dashboard.html', context)


@login_required
def tambah_barang(request):
    if request.method == 'POST':
        form = BarangForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('daftar_barang')  # pastikan URL ini ada
    else:
        form = BarangForm()
    return render(request, 'bahanbaku/form_barang.html', {'form': form, 'title': 'Tambah Barang'})
@login_required
def daftar_stok(request):
    barangs = Barang.objects.all()
    return render(request, 'bahanbaku/daftar_stok.html', {'barangs': barangs})
@login_required
def daftar_barang(request):
    barangs = Barang.objects.all()
    return render(request, 'bahanbaku/daftar_barang.html', {'barangs': barangs,
    })
@login_required
def daftar_quality(request):
    qualities = Quality.objects.all()
    return render(request, 'bahanbaku/daftar_quality.html', {'qualities': qualities})
@login_required
def daftar_supplier(request):
    suppliers = Supplier.objects.all()
    return render(request, 'bahanbaku/daftar_supplier.html', {'suppliers': suppliers})
@login_required
def daftar_nama_hasil_produksi(request):
    produksis = NamaHasilProduksi.objects.all()
    return render(request, 'bahanbaku/nama_produksi.html', {'produksis': produksis})
@login_required

@login_required
def edit_barang(request, pk):
    barang = get_object_or_404(Barang, pk=pk)
    if request.method == 'POST':
        form = BarangForm(request.POST, instance=barang)
        if form.is_valid():
            form.save()
            return redirect('daftar_barang')
    return redirect('daftar_barang')  # redirect meskipun tidak POST
@login_required
def hapus_barang(request, pk):
    barang = get_object_or_404(Barang, pk=pk)
    if request.method == 'POST':
        barang.delete()
    return redirect('daftar_barang')  # Langsung redirect

@login_required
def supplier_list(request):
    form = SupplierForm()
    suppliers = Supplier.objects.all()
    if request.method == 'POST':
        form = SupplierForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('daftar_supplier')
    return render(request, 'bahanbaku/supplier.html', {'form': form, 'suppliers': suppliers})
@login_required
def edit_supplier(request, pk):
    supplier = get_object_or_404(Supplier, pk=pk)
    if request.method == 'POST':
        form = SupplierForm(request.POST, instance=supplier)
        if form.is_valid():
            form.save()
            return redirect('daftar_supplier')
    return redirect('daftar_supplier')  # fallback tanpa JsonResponse
    

def delete_supplier(request, pk):
    supplier = get_object_or_404(Supplier, pk=pk)
    supplier.delete()
    return redirect('daftar_supplier')
@login_required

# Quality
def tambah_quality(request):
    form = QualityForm()
    qualities = Quality.objects.all()
    if request.method == 'POST':
        form = QualityForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('daftar_quality')
    return render(request, 'bahanbaku/quality.html', {'form': form, 'qualities': qualities})

@login_required
def edit_quality(request, pk):
    quality = get_object_or_404(Quality, pk=pk)
    if request.method == 'POST':
        nama_quality = request.POST.get('nama_quality')
        if nama_quality:
            quality.nama_quality = nama_quality
            quality.save()
            return redirect('daftar_quality')  # redirect ke daftar, dll.
    return render(request, 'bahanbaku/daftar_quality.html', {'quality': quality})

@login_required
def delete_quality(request, pk):
    quality = get_object_or_404(Quality, pk=pk)
    if request.method == 'POST':
        quality.delete()
        return redirect('daftar_quality')
    return render(request, 'bahanbaku/daftar_quality.html', {'quality': quality})

@login_required
# NamaHasilProduksi
def tambah_produksi(request):
    form = NamaHasilProduksiForm()
    produksis = NamaHasilProduksi.objects.all()
    if request.method == 'POST':
        form = NamaHasilProduksiForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('daftar_produksi')
    return render(request, 'bahanbaku/produksi.html', {'form': form, 'produksis': produksis})
@login_required
def edit_produksi(request, pk):
    produksi = get_object_or_404(NamaHasilProduksi, pk=pk)
    if request.method == 'POST':
        form = NamaHasilProduksiForm(request.POST, instance=produksi)
        if form.is_valid():
            form.save()
            return redirect('daftar_produksi')
    return JsonResponse({'error': 'Invalid request'}, status=400)
@login_required
def delete_produksi(request, pk):
    produksi = get_object_or_404(NamaHasilProduksi, pk=pk)
    produksi.delete()
    messages.success(request, "Data hasil produksi berhasil dihapus.")
    return redirect('daftar_produksi') 


# ================= BARANG MASUK ===================
@login_required
def daftar_barang_masuk(request):
    items = BarangMasuk.objects.select_related('barang', 'supplier').all()
    return render(request, 'bahanbaku/daftar_barang_masuk.html', {'items': items})

from django.db.models import Sum, Count
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import BarangMasuk

@login_required
def rekap_barang_masuk(request):
    tanggal_dari = request.GET.get('tanggal_dari')
    tanggal_sampai = request.GET.get('tanggal_sampai')

    # Filter tanggal jika diisi
    filter_kwargs = {}
    if tanggal_dari and tanggal_sampai:
        filter_kwargs['tanggal__range'] = (tanggal_dari, tanggal_sampai)
    elif tanggal_dari:
        filter_kwargs['tanggal__gte'] = tanggal_dari
    elif tanggal_sampai:
        filter_kwargs['tanggal__lte'] = tanggal_sampai

    rekap_masuk = (
        BarangMasuk.objects
        .filter(**filter_kwargs)
        .values(
            'tanggal',
            'barang__nama_barang',
            'supplier__nama_supplier'
        )
        .annotate(
            total_pcs=Sum('jumlah_pcs'),
            total_m3=Sum('jumlah_m3'),
            jumlah_transaksi=Count('id')
        )
        .order_by('-tanggal')
    )

    context = {
        'rekap_masuk': rekap_masuk,
        'tanggal_dari': tanggal_dari,
        'tanggal_sampai': tanggal_sampai,
    }
    return render(request, 'bahanbaku/rekap_barang_masuk.html', context)



# Tambah Barang Masuk
@login_required
def tambah_barang_masuk(request):
    form = BarangMasukForm(request.POST or None)
    
    if form.is_valid():
        with transaction.atomic():
            barang_masuk = form.save()

            # Update ke tabel Barang
            barang = barang_masuk.barang
            barang.jumlah_pcs += barang_masuk.jumlah_pcs
            barang.jumlah_m3 += barang_masuk.jumlah_m3
            barang.save()

        messages.success(request, "Data berhasil ditambahkan dan stok barang diperbarui.")
        return redirect('daftar_barang_masuk')

    return render(request, 'bahanbaku/form_barang_masuk.html', {'form': form})


def edit_barang_masuk(request, pk):
    item = get_object_or_404(BarangMasuk, pk=pk)
    barang = item.barang
    supplier = item.supplier  # kalau ingin ditampilkan di template
    jumlah_pcs_lama = item.jumlah_pcs
    jumlah_m3_lama = item.jumlah_m3

    form = BarangMasukForm(request.POST or None, instance=item)

    if form.is_valid():
        with transaction.atomic():
            barang_masuk_baru = form.save(commit=False)

            # Hitung selisih
            selisih_pcs = barang_masuk_baru.jumlah_pcs - jumlah_pcs_lama
            selisih_m3 = barang_masuk_baru.jumlah_m3 - jumlah_m3_lama

            # Update stok di model Barang
            barang.jumlah_pcs += selisih_pcs
            barang.jumlah_m3 += selisih_m3
            barang.save()

            barang_masuk_baru.save()

        messages.success(request, "Data berhasil diperbarui dan stok barang disesuaikan.")
        return redirect('daftar_barang_masuk')
    else:
        print("DEBUG: Form tidak valid")
        print(form.errors)

    return render(request, 'bahanbaku/edit_barang_masuk.html', {
        'form': form,
        'barang': barang,
        'supplier': supplier,
    })


# Hapus Barang Masuk
@login_required
def hapus_barang_masuk(request, pk):
    item = get_object_or_404(BarangMasuk, pk=pk)
    barang = item.barang

    if request.method == 'POST':
        with transaction.atomic():
            barang.jumlah_pcs -= item.jumlah_pcs
            barang.jumlah_m3 -= item.jumlah_m3
            barang.save()
            item.delete()

        messages.success(request, "Data berhasil dihapus dan stok barang dikurangi.")
        return redirect('daftar_barang_masuk')

    return render(request, 'bahanbaku/daftar_barang_masuk.html', {'object': item})

# ================= BARANG KELUAR ===================

# pastikan model Barang diimpor
@login_required
def daftar_barang_keluar(request): 
    items = BarangKeluar.objects.select_related('barang').all()
    daftar_barang = Barang.objects.all()
    return render(request, 'bahanbaku/daftar_barang_keluar.html', {
        'items': items,
        'daftar_barang': daftar_barang
    })
from django.db.models import Sum, Count
from django.contrib.auth.decorators import login_required

from django.db.models import Sum, Count

@login_required
def rekap_barang_keluar(request):
    tanggal_dari = request.GET.get('tanggal_dari')
    tanggal_sampai = request.GET.get('tanggal_sampai')

    filter_kwargs = {}
    if tanggal_dari and tanggal_sampai:
        filter_kwargs['tanggal__range'] = (tanggal_dari, tanggal_sampai)
    elif tanggal_dari:
        filter_kwargs['tanggal__gte'] = tanggal_dari
    elif tanggal_sampai:
        filter_kwargs['tanggal__lte'] = tanggal_sampai

    rekap_keluar = (
        BarangKeluar.objects
        .filter(**filter_kwargs)
        .values('tanggal', 'barang__nama_barang')
        .annotate(
            total_pcs=Sum('jumlah_pcs'),
            total_m3=Sum('jumlah_m3'),
            total_transaksi=Count('id')
        )
        .order_by('-tanggal')
    )

    context = {
        'rekap_keluar': rekap_keluar,
        'tanggal_dari': tanggal_dari,
        'tanggal_sampai': tanggal_sampai,
    }
    return render(request, 'bahanbaku/rekap_barang_keluar.html', context)


@login_required
def tambah_barang_keluar(request):
    form = BarangKeluarForm(request.POST or None)
    if form.is_valid():
        barang_keluar = form.save(commit=False)
        barang = barang_keluar.barang

        # Cek apakah stok cukup
        if barang.jumlah_pcs < barang_keluar.jumlah_pcs or Decimal(barang.jumlah_m3) < Decimal(barang_keluar.jumlah_m3):
            messages.error(request, "Stok barang tidak cukup!")
            return render(request, 'bahanbaku/form_barang_keluar.html', {'form': form})

        # Kurangi stok barang
        barang.jumlah_pcs -= barang_keluar.jumlah_pcs
        barang.jumlah_m3 = Decimal(barang.jumlah_m3) - Decimal(barang_keluar.jumlah_m3)
        barang.save()

        # Tambahkan ke stok proses produksi
        stok, created = StokProsesProduksi.objects.get_or_create(barang=barang)
        stok.total_pcs += barang_keluar.jumlah_pcs
        stok.total_m3 = Decimal(stok.total_m3) + Decimal(barang_keluar.jumlah_m3)
        stok.save()

        barang_keluar.save()
        messages.success(request, "Data berhasil ditambahkan.")
        return redirect('daftar_barang_keluar')

    return render(request, 'bahanbaku/form_barang_keluar.html', {'form': form})

@login_required
def edit_barang_keluar(request, pk):
    item = get_object_or_404(BarangKeluar, pk=pk)
    barang_lama = item.barang
    jumlah_pcs_lama = item.jumlah_pcs
    jumlah_m3_lama = item.jumlah_m3

    form = BarangKeluarForm(request.POST or None, instance=item)
    if form.is_valid():
        barang_keluar_baru = form.save(commit=False)
        barang_baru = barang_keluar_baru.barang
        jumlah_pcs_baru = barang_keluar_baru.jumlah_pcs
        jumlah_m3_baru = Decimal(barang_keluar_baru.jumlah_m3)

        # Kalau barangnya berubah
        if barang_lama != barang_baru:
            # Kembalikan stok ke barang_lama
            barang_lama.jumlah_pcs += jumlah_pcs_lama
            barang_lama.jumlah_m3 += jumlah_m3_lama
            barang_lama.save()

            stok_lama, _ = StokProsesProduksi.objects.get_or_create(barang=barang_lama)
            stok_lama.total_pcs -= jumlah_pcs_lama
            stok_lama.total_m3 -= jumlah_m3_lama
            stok_lama.save()

            # Kurangi stok dari barang_baru
            barang_baru.jumlah_pcs -= jumlah_pcs_baru
            barang_baru.jumlah_m3 -= jumlah_m3_baru
            barang_baru.save()

            stok_baru, _ = StokProsesProduksi.objects.get_or_create(barang=barang_baru)
            stok_baru.total_pcs += jumlah_pcs_baru
            stok_baru.total_m3 += jumlah_m3_baru
            stok_baru.save()

        else:
            # Kalau barang sama, cukup hitung selisihnya
            delta_pcs = jumlah_pcs_baru - jumlah_pcs_lama
            delta_m3 = jumlah_m3_baru - jumlah_m3_lama

            barang_baru.jumlah_pcs -= delta_pcs
            barang_baru.jumlah_m3 -= delta_m3
            barang_baru.save()

            stok, _ = StokProsesProduksi.objects.get_or_create(barang=barang_baru)
            stok.total_pcs += delta_pcs
            stok.total_m3 += delta_m3
            stok.save()

        # Simpan perubahan
        barang_keluar_baru.save()

        messages.success(request, "Data berhasil diperbarui.")
        return redirect('daftar_barang_keluar')

    return render(request, 'bahanbaku/form_barang_keluar.html', {'form': form})

@login_required
def hapus_barang_keluar(request, pk):
    item = get_object_or_404(BarangKeluar, pk=pk)
    if request.method == 'POST':
        barang = item.barang

        # Kembalikan ke stok barang
        barang.jumlah_pcs += item.jumlah_pcs
        barang.jumlah_m3 += item.jumlah_m3
        barang.save()

        # Kurangi stok proses produksi
        stok = StokProsesProduksi.objects.get(barang=barang)
        stok.total_pcs -= item.jumlah_pcs
        stok.total_m3 -= item.jumlah_m3
        stok.save()

        item.delete()
        messages.success(request, "Data berhasil dihapus.")
        return redirect('daftar_barang_keluar')
    return render(request, 'bahanbaku/konfirmasi_hapus.html', {'object': item})



# ================= STOK PROSES PRODUKSI ===================
@login_required
def daftar_stok_proses_produksi(request):
    daftar_stok = StokProsesProduksi.objects.select_related('barang').all()
    return render(request, 'bahanbaku/daftar_stok_proses.html', {'daftar_stok': daftar_stok})

from django.utils.dateparse import parse_date

def rekap_bulan_Hasil_Produksi(request):
    tanggal_dari = request.GET.get('tanggal_dari')
    tanggal_sampai = request.GET.get('tanggal_sampai')

    # Siapkan filter jika tanggal diisi
    filter_kwargs = {}
    if tanggal_dari and tanggal_sampai:
        filter_kwargs['tanggal__range'] = (tanggal_dari, tanggal_sampai)
    elif tanggal_dari:
        filter_kwargs['tanggal__gte'] = tanggal_dari
    elif tanggal_sampai:
        filter_kwargs['tanggal__lte'] = tanggal_sampai

    rekap_masuk = (
        HasilProduksi.objects
        .filter(**filter_kwargs)
        .values(
            'tanggal',  # Langsung tampilkan per tanggal
            'nama_barang__nama_barang',
            'quality__nama_quality'
        )
        .annotate(
            total_pcs=Sum('pcs'),
            total_m3=Sum('m3'),
            total_transaksi=Count('id')
        )
        .order_by('-tanggal')
    )

    context = {
        'rekap_masuk': rekap_masuk,
        'tanggal_dari': tanggal_dari,
        'tanggal_sampai': tanggal_sampai,
    }
    return render(request, 'bahanbaku/rekap_bulanan_hasil.html', context)



# ================= HASIL PRODUKSI ===================
@login_required
def daftar_hasil_produksi(request):
    items = HasilProduksi.objects.select_related('stok_proses_produksi', 'nama_barang', 'quality').all()
    return render(request, 'bahanbaku/daftar_hasil_produksi.html', {'items': items})


@login_required
def tambah_hasil_produksi(request):
    form = HasilProduksiForm(request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            hasil = form.save(commit=False)
            stok = hasil.stok_proses_produksi
            # Cek apakah stok cukup
            if stok.total_pcs < hasil.pcs or stok.total_m3 < hasil.m3:
                messages.error(request, "Stok proses produksi tidak mencukupi!")
                return render(request, 'bahanbaku/form_hasil_produksi.html', {'form': form})
            # Kurangi stok
            stok.total_pcs -= hasil.pcs
            stok.total_m3 -= hasil.m3

            stok.save()
            hasil.save()

            messages.success(request, "Data berhasil ditambahkan.")
            return redirect('daftar_hasil_produksi')
        else:
            print("FORM TIDAK VALID")
            print(form.errors)

    return render(request, 'bahanbaku/form_hasil_produksi.html', {'form': form})


from django.contrib import messages

def edit_hasil_produksi(request, pk):
    item = get_object_or_404(HasilProduksi, pk=pk)
    stok = item.stok_proses_produksi

    # Simpan nilai lama
    pcs_lama = item.pcs
    m3_lama = item.m3
    sisa_pcs_lama = item.sisa_pcs
    sisa_m3_lama = item.sisa_m3

    if request.method == 'POST':
        form = HasilProduksiForm(request.POST, instance=item)

        if form.is_valid():
            hasil_baru = form.save(commit=False)

            # Hitung selisih stok
            selisih_pcs = hasil_baru.pcs - pcs_lama
            selisih_m3 = hasil_baru.m3 - m3_lama

            print(f"[DEBUG] PCS lama: {pcs_lama}, baru: {hasil_baru.pcs}, selisih: {selisih_pcs}")
            print(f"[DEBUG] M3  lama: {m3_lama}, baru: {hasil_baru.m3}, selisih: {selisih_m3}")

            # Update stok
            stok.total_pcs -= selisih_pcs
            stok.total_m3 -= selisih_m3
            stok.save()

            # Update sisa berdasarkan selisih
            hasil_baru.sisa_pcs = sisa_pcs_lama + selisih_pcs
            hasil_baru.sisa_m3 = round(sisa_m3_lama + selisih_m3, 4)


            print(f"[DEBUG] Sisa PCS baru: {hasil_baru.sisa_pcs}")
            print(f"[DEBUG] Sisa M3 baru: {hasil_baru.sisa_m3}")

            hasil_baru.save()
            messages.success(request, "Data berhasil diperbarui.")
            return redirect('daftar_hasil_produksi')
        else:
            print("[DEBUG] Form tidak valid:", form.errors)
            messages.error(request, "Gagal memperbarui data. Pastikan semua isian benar.")
    else:
        form = HasilProduksiForm(instance=item)

    return render(request, 'bahanbaku/daftar_hasil_produksi.html', {
        'form': form,
        'item': item,
        'stok_list': StokProsesProduksi.objects.all(),
        'nama_barang_list': NamaHasilProduksi.objects.all(),
        'quality_list': Quality.objects.all(),
    })


@login_required
def hapus_hasil_produksi(request, pk):
    item = get_object_or_404(HasilProduksi, pk=pk)

    if request.method == 'POST':
        stok = item.stok_proses_produksi

        if stok:
            # Pakai sisa_pcs dan sisa_m3 karena yang belum terpakai
            stok.total_pcs += item.sisa_pcs
            stok.total_m3 += item.sisa_m3
            stok.save()

        item.delete()
        messages.success(request, "Data berhasil dihapus.")
        return redirect('daftar_hasil_produksi')

    return render(request, 'bahanbaku/daftar_hasil_produksi.html', {'object': item})


from django.db.models import Sum

def daftar_stok_hasil_produksi(request):
    hasil_produksi = (
        HasilProduksi.objects
        .values(
            'nama_barang__nama_barang', 
            'quality__nama_quality', 
            'tebal', 
            'lebar', 
            'panjang'
        )
        .annotate(
            total_pcs=Sum('pcs'),
            total_m3=Sum('m3'),
            sisa_pcs=Sum('sisa_pcs'),
            sisa_m3=Sum('sisa_m3'),
        )
        .order_by('nama_barang__nama_barang', 'quality__nama_quality', 'tebal', 'lebar', 'panjang')
    )

    context = {
        'hasil_produksi': hasil_produksi,
    }
    return render(request, 'bahanbaku/daftar_stok_hasil.html', context)


from django.shortcuts import render, redirect
from django.db.models import Sum, Count
from django.utils.timezone import now
from .models import Penjualan, DetailPenjualan
from .forms import PenjualanForm

def tambah_penjualan(request):
    if request.method == 'POST':
        form = PenjualanForm(request.POST)
        formset = DetailPenjualanFormSet(request.POST)

        if form.is_valid() and formset.is_valid():
            penjualan = form.save()
            details = formset.save(commit=False)

            for detail in details:
                detail.penjualan = penjualan
                detail.save()  # akan mengurangi stok karena udah di model DetailPenjualan
            return redirect('daftar_penjualan')  # buat ini di urls.py
    else:
        form = PenjualanForm()
        formset = DetailPenjualanFormSet()

    return render(request, 'bahanbaku/form_penjualan.html', {
        'form': form,
        'formset': formset,
    })

# Daftar Penjualan

def daftar_penjualan(request):
    # Ambil semua detail penjualan untuk ditampilkan
    detail_penjualans = DetailPenjualan.objects.select_related(
        'penjualan',
        'hasil_produksi',
        'penjualan__pembeli',
        'hasil_produksi__nama_barang',
        'hasil_produksi__quality'
    ).order_by('-penjualan__tanggal')

    # Siapkan set untuk mengambil semua penjualan unik
    penjualan_ids = {dp.penjualan.pk for dp in detail_penjualans}
    penjualans = Penjualan.objects.filter(pk__in=penjualan_ids).select_related('pembeli').order_by('-tanggal')
    
    formset_dict = {}
    for penjualan in penjualans:
        for detail in penjualan.details.all():
            fs = DetailPenjualanFormSet(instance=penjualan, prefix=f'formset_{detail.pk}')
            # Cari form yang pk-nya sama dengan detail.pk
            for form in fs.forms:
                if form.instance.pk == detail.pk:
                    formset_dict[detail.pk] = form
                    break

    return render(request, 'bahanbaku/daftar_penjualan.html', {
        'penjualans': penjualans,
        'detail_penjualans': detail_penjualans,
        'formset_dict': formset_dict,
    })

# Rekap Bulanan
def rekap_bulan_penjualan(request):
    bulan_ini = now().month
    tahun_ini = now().year

    rekap = DetailPenjualan.objects.filter(
        penjualan__tanggal__month=bulan_ini,
        penjualan__tanggal__year=tahun_ini
    ).values(
        'hasil_produksi__nama_barang__nama_barang', 
        'hasil_produksi__quality__nama_quality',
        'hasil_produksi__tebal',
        'hasil_produksi__lebar',
        'hasil_produksi__panjang'
    ).annotate(
        total_pcs=Sum('jumlah_pcs'),
        total_m3=Sum('jumlah_m3'),
        jumlah_transaksi=Count('id'),
        tanggal=Min('penjualan__tanggal') 
    ).order_by('-total_pcs')

    return render(request, 'bahanbaku/rekap_bulanan_penjualan.html', {
        'rekap': rekap,
        'bulan': bulan_ini,
        'tahun': tahun_ini,
    })

from django.db import transaction
from django.contrib import messages
from django.views.decorators.http import require_POST
from django.db import transaction
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from pprint import pprint
class RequiredFormSet(BaseInlineFormSet):
    def clean(self):
        super().clean()
        for form in self.forms:
            if not form.cleaned_data:
                continue

            # Cek apakah user mengisi salah satu field penting
            is_filled = (
                form.cleaned_data.get('hasil_produksi') or
                form.cleaned_data.get('jumlah_pcs') or
                form.cleaned_data.get('jumlah_m3')
            )

            # Kalau gak isi apapun dan bukan DELETE, anggap minta hapus
            if not is_filled:
                form.cleaned_data['DELETE'] = True


DetailPenjualanFormSet = inlineformset_factory(
    Penjualan,
    DetailPenjualan,
    form=DetailPenjualanForm,
    fields=['hasil_produksi', 'jumlah_pcs', 'jumlah_m3'],
    extra=1,
    can_delete=True,
    formset=RequiredFormSet  # Pakai ini biar extra form yang kosong nggak ngeganggu
)
from django.forms import inlineformset_factory
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib import messages
from django.views.decorators.http import require_POST
from django.db import transaction

@require_POST
def edit_penjualan(request, pk):
    penjualan = get_object_or_404(Penjualan, pk=pk)

    DetailPenjualanFormSet = inlineformset_factory(
        Penjualan,
        DetailPenjualan,
        form=DetailPenjualanForm,
        fields=['hasil_produksi', 'jumlah_pcs', 'jumlah_m3'],
        extra=0,
        can_delete=True
    )

    formset = DetailPenjualanFormSet(request.POST, instance=penjualan, prefix=f'formset_{pk}')
    detail_penjualans = [form.instance for form in formset.forms]
    zipped_formset = zip(formset.forms, detail_penjualans)

    print(f"📋 PenjualanForm & Formset berhasil diinisialisasi dengan prefix formset_{pk}")
    # ⬇️ Taro DI SINI
    formset_dict = {form.instance.pk: form for form in formset.forms}
    management_forms_dict = {form.instance.pk: formset.management_form for form in formset.forms}
    print("🧩 formset_dict keys:", formset_dict.keys())
    print("🧩 detail_penjualans PKs:", [d.pk for d in detail_penjualans])
    if formset.is_valid():
        print("✅ Formset valid, lanjut proses simpan...")
        try:
            with transaction.atomic():
                for i, form_detail in enumerate(formset.forms):
                    if form_detail.cleaned_data and not form_detail.cleaned_data.get('DELETE', False):
                        hasil_produksi = form_detail.cleaned_data.get('hasil_produksi')
                        jumlah_pcs = form_detail.cleaned_data.get('jumlah_pcs') or 0

                        if hasil_produksi:
                            tebal = hasil_produksi.tebal
                            lebar = hasil_produksi.lebar
                            panjang = hasil_produksi.panjang

                            jumlah_m3 = (tebal * lebar * panjang * jumlah_pcs) / 1_000_000_000

                            sisa_pcs = hasil_produksi.pcs - jumlah_pcs
                            sisa_m3 = hasil_produksi.m3 - jumlah_m3

                            detail_instance = form_detail.instance
                            detail_instance.jumlah_pcs = jumlah_pcs
                            detail_instance.jumlah_m3 = jumlah_m3
                            detail_instance.tebal = tebal
                            detail_instance.lebar = lebar
                            detail_instance.panjang = panjang
                            detail_instance.sisa_pcs = sisa_pcs
                            detail_instance.sisa_m3 = sisa_m3

                formset.save()
                messages.success(request, "Penjualan berhasil diperbarui.")
                print("✅ Penjualan & Detail berhasil disimpan")
                return redirect('daftar_penjualan')

        except Exception as e:
            messages.error(request, f"Gagal menyimpan: {e}")
            print("❌ ERROR saat simpan data:", e)

    else:
        print("❌ Formset tidak valid.")
        for i, f in enumerate(formset.forms):
            print(f"🔍 Formset #{i} errors:", f.errors)
            print(f"🔍 Formset #{i} cleaned_data:", getattr(f, 'cleaned_data', 'belum dibersihkan'))
        print("⚠️ NON-FORM errors:", formset.non_form_errors())

    return render(request, 'bahanbaku/daftar_penjualan.html', {
        'formset': formset,
        'zipped_formset': zipped_formset,
        'penjualan': penjualan,
        'detail_penjualans': detail_penjualans,
        'formset_dict': formset_dict,
        'management_forms_dict': management_forms_dict,
    })


def edit_penjualan1(request, pk):
    penjualan = get_object_or_404(Penjualan, pk=pk)

    if request.method == 'POST':
        form = PenjualanForm(request.POST, instance=penjualan)
        formset = DetailPenjualanFormSets(request.POST, instance=penjualan)

        print("POST received.")
        print("Form valid?", form.is_valid())
        print("Formset valid?", formset.is_valid())

        if form.is_valid() and formset.is_valid():
            penjualan = form.save(commit=False)
            penjualan.save()

            details = formset.save(commit=False)

            for detail in details:
                # Abaikan form kosong
                if not detail.hasil_produksi or not detail.jumlah_pcs:
                    continue

                detail.penjualan = penjualan
                detail.save()

            # Hapus form yang ditandai DELETE
            for detail in formset.deleted_objects:
                detail.delete()

            formset.save_m2m()
            return redirect('daftar_penjualan')
        else:
            print("Form errors:", form.errors)
            print("Formset errors:")
            for subform in formset:
                print(subform.errors)
    else:
        form = PenjualanForm(instance=penjualan)
        formset = DetailPenjualanFormSets(instance=penjualan)

    print("GET request. Jumlah form dalam formset:", len(formset.forms))
    for i, f in enumerate(formset.forms):
        print(f"Form {i} - hasil_produksi: {f.initial.get('hasil_produksi')}, jumlah_pcs: {f.initial.get('jumlah_pcs')}")

    context = {
        'form': form,
        'formset': formset,
    }
    return render(request, 'bahanbaku/edit_penjualan.html', context)




from django.views.decorators.http import require_POST

@require_POST
def delete_penjualan(request, pk):
    penjualan = get_object_or_404(Penjualan, pk=pk)

    try:
        with transaction.atomic():
            for detail in penjualan.details.all():
                detail.delete()  # Pastikan ini memicu stok kembali

            penjualan.delete()
            messages.success(request, "Penjualan berhasil dihapus.")
    except Exception as e:
        messages.error(request, f"Gagal menghapus penjualan: {str(e)}")

    return redirect('daftar_penjualan')

def tambah_pembeli(request):
    if request.method == 'POST':
        form = PembeliForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('daftar_pembeli')
    else:
        form = PembeliForm()
    return render(request, 'bahanbaku/form_pembeli.html', {'form': form})

def daftar_pembeli(request):
    pembeli_list = Pembeli.objects.all().order_by('nama')
    print("JUMLAH DATA:", pembeli_list.count())  # Tambahkan ini
    return render(request, 'bahanbaku/daftar_pembeli.html', {'pembeli_list': pembeli_list})

from django.shortcuts import get_object_or_404

def edit_pembeli(request, id):
    pembeli = get_object_or_404(Pembeli, id=id)
    if request.method == 'POST':
        nama_baru = request.POST.get('nama')
        print("DATA MASUK:", nama_baru)  # debug

        pembeli.nama = nama_baru
        pembeli.save()

        return redirect('daftar_pembeli')
    return render(request, 'bahanbaku/daftar_pembeli.html', {'pembeli': pembeli})


def hapus_pembeli(request, pk):
    pembeli = get_object_or_404(Pembeli, pk=pk)
    if request.method == 'POST':
        pembeli.delete()
        return redirect('daftar_pembeli')
    return HttpResponseNotAllowed(['POST'])

