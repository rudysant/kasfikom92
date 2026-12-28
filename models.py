from django.db import models
from decimal import Decimal

# Create your models here.
class Transaksi(models.Model):
    transaksi_tanggal = models.DateField()
    transaksi_detail = models.CharField(max_length=200)
    transaksi_kategori =  models.CharField(max_length=50, choices=[
         ('Saldo','Saldo'),
         ('Donasi_masuk_pribadi', 'Donasi_masuk_pribadi'),
         ('Donasi_masuk_lain', 'Donasi_masuk_lain'),
         ('Donasi_keluar_uangduka', 'Donasi_keluar_uangduka'),
         ('Donasi_keluar_bantuankuliah', 'Donasi_keluar_bantuankuliah'),
         ('Donasi_keluar_lain', 'Donasi_keluar_lain'),
         ('Pinjaman_keluar', 'Pinjaman_keluar'),
         ('Pinjaman_masuk', 'Pinjaman_masuk'),
         ('Biaya_rekening', 'Biaya_rekening'),
         ('Pajak_bunga','Pajak_bunga'),
         ])
    transaksi_nama = models.CharField(max_length=50, choices=[
        ('BatmanD92', 'BatmanD92'),
        ('IronmanD92', 'IronmanD92'),
        ], blank=True)
    transaksi_nominal =  models.DecimalField(max_digits=15, decimal_places=0, default=Decimal('0'))

    class Meta:
        verbose_name = "Transaksi"
        verbose_name_plural = "Transaksi"