from django import forms
from .models import Supplier, Barang, NamaHasilProduksi, Quality
from .models import BarangMasuk, BarangKeluar, StokProsesProduksi, HasilProduksi,Penjualan,Pembeli,DetailPenjualan
from django.contrib.auth.models import User
from django.forms import  inlineformset_factory

class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput())
    confirm_password = forms.CharField(widget=forms.PasswordInput())

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password != confirm_password:
            raise forms.ValidationError("Password tidak cocok.")

class SupplierForm(forms.ModelForm):
    class Meta:
        model = Supplier
        fields = '__all__'
        widgets = {
            'nama_supplier': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nama Supplier'
            }),
        }



class BarangForm(forms.ModelForm):
    class Meta:
        model = Barang
        fields = ['nama_barang']  # cuma input nama aja
        widgets = {
            'nama_barang': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nama Barang'
            }),
        }


class NamaHasilProduksiForm(forms.ModelForm):
    class Meta:
        model = NamaHasilProduksi
        fields = '__all__'
        widgets = {
            'nama_barang': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nama Hasil Produksi'
            }),
        }

class QualityForm(forms.ModelForm):
    class Meta:
        model = Quality
        fields = '__all__'
        widgets = {
            'nama_quality': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nama Quality'
            }),
        }


class BarangMasukForm(forms.ModelForm):
    class Meta:
        model = BarangMasuk
        fields = '__all__'
        widgets = {
            'barang': forms.Select(attrs={'class': 'form-control'}),
            'supplier': forms.Select(attrs={'class': 'form-control'}),
            'jumlah_pcs': forms.NumberInput(attrs={
                'class': 'form-control', 'placeholder': 'Jumlah PCS'
            }),
            'jumlah_m3': forms.NumberInput(attrs={
                'class': 'form-control', 'placeholder': 'Jumlah m³'
            }),
            'tanggal': forms.DateTimeInput(attrs={
                'class': 'form-control', 'type': 'datetime-local'
            }),
        }

class BarangKeluarForm(forms.ModelForm):
    class Meta:
        model = BarangKeluar
        fields = '__all__'
        widgets = {
            'barang': forms.Select(attrs={'class': 'form-control'}),
            'jumlah_pcs': forms.NumberInput(attrs={
                'class': 'form-control', 'placeholder': 'Jumlah PCS'
            }),
            'jumlah_m3': forms.NumberInput(attrs={
                'class': 'form-control', 'placeholder': 'Jumlah m³'
            }),
            'tanggal': forms.DateTimeInput(attrs={
                'class': 'form-control', 'type': 'datetime-local'
            }),
        }

class StokProsesProduksiForm(forms.ModelForm):
    class Meta:
        model = StokProsesProduksi
        fields = '__all__'
        widgets = {
            'barang': forms.Select(attrs={'class': 'form-control'}),
            'barang_keluar': forms.Select(attrs={'class': 'form-control'}),
            'total_pcs': forms.NumberInput(attrs={
                'class': 'form-control', 'placeholder': 'Total PCS'
            }),
            'total_m3': forms.NumberInput(attrs={
                'class': 'form-control', 'placeholder': 'Total m³'
            }),
        }

class HasilProduksiForm(forms.ModelForm):
    class Meta:
        model = HasilProduksi
        exclude = ['sisa_pcs', 'sisa_m3']  # exclude biar gak ikut validasi
        widgets = {
            'stok_proses_produksi': forms.Select(attrs={
                'class': 'form-control'
            }),
            'nama_barang': forms.Select(attrs={
                'class': 'form-control'
            }),
            'quality': forms.Select(attrs={
                'class': 'form-control'
            }),
            'tebal': forms.NumberInput(attrs={
                'id': 'tebal',
                'class': 'form-control',
                'placeholder': 'Tebal'
            }),
            'lebar': forms.NumberInput(attrs={
                'id': 'lebar',
                'class': 'form-control',
                'placeholder': 'Lebar'
            }),
            'panjang': forms.NumberInput(attrs={
                'id': 'panjang',
                'class': 'form-control',
                'placeholder': 'Panjang'
            }),
            'pcs': forms.NumberInput(attrs={
                'id': 'pcs',
                'class': 'form-control',
                'placeholder': 'PCS'
            }),
            'm3': forms.NumberInput(attrs={
                'id': 'm3',
                'class': 'form-control',
                'placeholder': 'Volume m³',
                'readonly': 'readonly'
            }),
            'tanggal': forms.DateTimeInput(attrs={
                'class': 'form-control',
                'type': 'datetime-local'
            }),
        }


class PenjualanForm(forms.ModelForm):
    class Meta:
        model = Penjualan
        fields = ['tanggal', 'pembeli', 'tebal', 'lebar', 'panjang']
        widgets = {
            'tanggal': forms.DateTimeInput(attrs={'type': 'datetime-local', 'class': 'form-control'}),
            'tebal': forms.NumberInput(attrs={'step': '0.01', 'class': 'form-control'}),
            'lebar': forms.NumberInput(attrs={'step': '0.01', 'class': 'form-control'}),
            'panjang': forms.NumberInput(attrs={'step': '0.01', 'class': 'form-control'}),
            'pembeli': forms.Select(attrs={'class': 'form-select'}),
        }

class DetailPenjualanForm(forms.ModelForm):
    class Meta:
        model = DetailPenjualan
        fields = ['hasil_produksi', 'jumlah_pcs', 'jumlah_m3']
        widgets = {
            'hasil_produksi': forms.Select(attrs={'class': 'form-select'}),
            'jumlah_pcs': forms.NumberInput(attrs={'class': 'form-control'}),
            'jumlah_m3': forms.NumberInput(attrs={'step': '0.0001', 'class': 'form-control'}),
        }




class PembeliForm(forms.ModelForm):
    class Meta:
        model = Pembeli
        fields = ['nama']
        widgets = {
            'nama': forms.TextInput(attrs={'class': 'form-control'}),
        }


