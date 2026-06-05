from django.db import models
from django.contrib.auth.models import User
from django.forms import ValidationError
from django.utils import timezone

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    # Tambahkan field tambahan jika dibutuhkan
    bio = models.TextField(blank=True)

    def __str__(self):
        return self.user.username
class Pembeli(models.Model):
    nama = models.CharField(max_length=100)
    def __str__(self):
        return self.nama

class Supplier(models.Model):
    nama_supplier = models.CharField(max_length=100)

    def __str__(self):
        return self.nama_supplier

class Barang(models.Model):
    nama_barang = models.CharField(max_length=100)
    jumlah_pcs = models.IntegerField(default=0)
    jumlah_m3 = models.DecimalField(max_digits=10, decimal_places=4, default=0.0000)

    def __str__(self):
        return self.nama_barang

class NamaHasilProduksi(models.Model):
    nama_barang = models.CharField(max_length=100)

    def __str__(self):
        return self.nama_barang

class Quality(models.Model):
    nama_quality = models.CharField(max_length=100)

    def __str__(self):
        return self.nama_quality

class BarangMasuk(models.Model):
    barang = models.ForeignKey(Barang, on_delete=models.CASCADE)
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE)
    jumlah_pcs = models.IntegerField(default=0)
    jumlah_m3 = models.DecimalField(max_digits=10, decimal_places=4, default=0.0000)
    tanggal = models.DateTimeField(null=True, blank=True)  # <= bisa input manual

class BarangKeluar(models.Model):
    barang = models.ForeignKey(Barang, on_delete=models.CASCADE)
    jumlah_pcs = models.IntegerField(default=0)
    jumlah_m3 = models.DecimalField(max_digits=10, decimal_places=4, default=0.0000)
    tanggal = models.DateTimeField(null=True, blank=True)  # <= bisa input manual

class StokProsesProduksi(models.Model):
    barang = models.ForeignKey(Barang, on_delete=models.CASCADE)
    barang_keluar = models.ForeignKey(BarangKeluar, on_delete=models.SET_NULL, null=True, blank=True)
    total_pcs = models.IntegerField(default=0)
    total_m3 = models.DecimalField(max_digits=10, decimal_places=4, default=0.0000)
    def __str__(self):
        return f"{self.barang.nama_barang}"


class HasilProduksi(models.Model):
    stok_proses_produksi = models.ForeignKey(StokProsesProduksi, on_delete=models.CASCADE)
    nama_barang = models.ForeignKey(NamaHasilProduksi, on_delete=models.CASCADE)
    quality = models.ForeignKey(Quality, on_delete=models.CASCADE)
    tebal = models.FloatField()
    lebar = models.FloatField()
    panjang = models.FloatField()
    pcs = models.IntegerField()
    m3 = models.DecimalField(max_digits=10, decimal_places=4, default=0.0000)
    sisa_pcs = models.IntegerField(default=0)
    sisa_m3 = models.DecimalField(max_digits=10, decimal_places=4, default=0.0000)
    tanggal = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.nama_barang} - {self.quality} - {self.tebal} mm"

    def save(self, *args, **kwargs):
    # Jika buat pertama kali (sisa belum diisi), inisialisasi
        if self._state.adding:
            self.sisa_pcs = self.pcs
            self.sisa_m3 = self.m3
        super().save(*args, **kwargs)



class Penjualan(models.Model):
    pembeli = models.ForeignKey(Pembeli, on_delete=models.SET_NULL, null=True, blank=True)
    tanggal = models.DateTimeField(null=True, blank=True)
    tebal = models.FloatField()
    lebar = models.FloatField()
    panjang = models.FloatField()
    
    def __str__(self):
        return f"Penjualan ke {self.pembeli.nama if self.pembeli else 'N/A'}"

class DetailPenjualan(models.Model):
    penjualan = models.ForeignKey(Penjualan, on_delete=models.CASCADE, related_name='details')
    hasil_produksi = models.ForeignKey(HasilProduksi, on_delete=models.CASCADE)
    jumlah_pcs = models.IntegerField()
    jumlah_m3 = models.DecimalField(max_digits=10, decimal_places=4)

    def save(self, *args, **kwargs):
        if self.pk:
            old = DetailPenjualan.objects.get(pk=self.pk)
            delta_pcs = self.jumlah_pcs - old.jumlah_pcs
            delta_m3 = self.jumlah_m3 - old.jumlah_m3
        else:
            delta_pcs = self.jumlah_pcs
            delta_m3 = self.jumlah_m3

        # Validasi
        if self.hasil_produksi.sisa_pcs - delta_pcs < 0:
            raise ValidationError("Sisa PCS tidak mencukupi.")
        if self.hasil_produksi.sisa_m3 - delta_m3 < 0:
            raise ValidationError("Sisa M3 tidak mencukupi.")

        self.hasil_produksi.sisa_pcs -= delta_pcs
        self.hasil_produksi.sisa_m3 -= delta_m3
        self.hasil_produksi.save()

        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        # Jika data dihapus, kembalikan stok
        self.hasil_produksi.sisa_pcs += self.jumlah_pcs
        self.hasil_produksi.sisa_m3 += self.jumlah_m3
        self.hasil_produksi.save()
        super().delete(*args, **kwargs)

