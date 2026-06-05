from django.contrib import admin
from .models import (
    Supplier, Barang, NamaHasilProduksi, Quality,
    BarangMasuk, BarangKeluar, StokProsesProduksi, HasilProduksi,Penjualan,Pembeli,DetailPenjualan
)
from .models import Profile

admin.site.register(Profile)
admin.site.register(Supplier)
admin.site.register(Barang)
admin.site.register(NamaHasilProduksi)
admin.site.register(Quality)
admin.site.register(BarangMasuk)
admin.site.register(BarangKeluar)
admin.site.register(StokProsesProduksi)
admin.site.register(HasilProduksi)
admin.site.register(Penjualan)
admin.site.register(Pembeli)
admin.site.register(DetailPenjualan)
