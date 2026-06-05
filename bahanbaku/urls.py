from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/register-user/', views.register_user, name='register_user'),
    path('barang/tambah/', views.tambah_barang, name='tambah_barang'),

    path('barang/edit/<int:pk>/', views.edit_barang, name='edit_barang'),
    path('barang/hapus/<int:pk>/', views.hapus_barang, name='hapus_barang'),

    path('supplier/', views.supplier_list, name='supplier_list'),
    path('Suplier/edit/<int:pk>/', views.edit_supplier, name='edit_supplier'),
    path('Suplier/delete/<int:pk>/', views.delete_supplier, name='delete_supplier'),


    path('quality/', views.tambah_quality, name='tambah_quality'),
    path('edit_quality/<int:pk>/', views.edit_quality, name='edit_quality'),
    path('delete_quality/<int:pk>/', views.delete_quality, name='delete_quality'),

    path('produksi/', views.tambah_produksi, name='tambah_produksi'),
    path('edit_produksi/<int:pk>/', views.edit_produksi, name='edit_produksi'),
    path('delete_produksi/<int:pk>/', views.delete_produksi, name='delete_produksi'),

    path('daftar-barang/', views.daftar_barang, name='daftar_barang'),
    path('daftar-quality/', views.daftar_quality, name='daftar_quality'),
    path('daftar-supplier/', views.daftar_supplier, name='daftar_supplier'),
    path('daftar-produksi/', views.daftar_nama_hasil_produksi, name='daftar_produksi'),

    path('rekap-barang-masuk/', views.rekap_barang_masuk, name='rekap_barang_masuk'),
    path('rekap-barang-keluar/', views.rekap_barang_keluar, name='rekap_barang_keluar'),
    path('rekap-hasil-produksi/', views.rekap_bulan_Hasil_Produksi, name='rekap_bulanan_hasil'),
    path('rekap-penjualan/', views.rekap_bulan_penjualan, name='rekap_bulan_penjualan'),

    path('barang-masuk/', views.daftar_barang_masuk, name='daftar_barang_masuk'),
    path('barang-masuk/tambah/', views.tambah_barang_masuk, name='tambah_barang_masuk'),
    path('barang-masuk/edit/<int:pk>/', views.edit_barang_masuk, name='edit_barang_masuk'),
    path('barang-masuk/hapus/<int:pk>/', views.hapus_barang_masuk, name='hapus_barang_masuk'),

    path('barangkeluar/', views.daftar_barang_keluar, name='daftar_barang_keluar'),
    path('barangkeluar/tambah/', views.tambah_barang_keluar, name='tambah_barang_keluar'),
    path('barangkeluar/edit/<int:pk>/', views.edit_barang_keluar, name='edit_barang_keluar'),
    path('barangkeluar/hapus/<int:pk>/', views.hapus_barang_keluar, name='hapus_barang_keluar'),

    path('hasil-produksi/', views.daftar_hasil_produksi, name='daftar_hasil_produksi'),
    path('hasil-produksi/tambah/', views.tambah_hasil_produksi, name='tambah_hasil_produksi'),
    path('hasil-produksi/edit/<int:pk>/', views.edit_hasil_produksi, name='edit_hasil_produksi'),
    path('hasil-produksi/hapus/<int:pk>/', views.hapus_hasil_produksi, name='hapus_hasil_produksi'),

    path('penjualan/tambah/', views.tambah_penjualan, name='tambah_penjualan'),
    path('penjualan/', views.daftar_penjualan, name='daftar_penjualan'),
    path('penjualan/<int:pk>/edit/', views.edit_penjualan, name='edit_penjualan'),
    path('penjualan/<int:pk>/delete/', views.delete_penjualan, name='delete_penjualan'),
    path('penjualan/<int:pk>/edit1/', views.edit_penjualan1, name='edit_penjualan1'),


    path('pembeli/tambah/', views.tambah_pembeli, name='tambah_pembeli'),
    path('pembeli/', views.daftar_pembeli, name='daftar_pembeli'),
    path('pembeli/edit/<int:id>/', views.edit_pembeli, name='edit_pembeli'),
    path('pembeli/hapus/<int:pk>/', views.hapus_pembeli, name='hapus_pembeli'),

    path('stok-proses/', views.daftar_stok_proses_produksi, name='daftar_stok_proses'),
    path('Stock/', views.daftar_stok, name='daftar_stok'),
    path('stok-hasil-produksi/', views.daftar_stok_hasil_produksi, name='daftar_stok_hasil_produksi'),


]
