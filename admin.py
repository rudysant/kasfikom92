from django.contrib import admin

# Register your models here.
from . models import Transaksi

class TransaksiA(admin.ModelAdmin):
    list_display = ('transaksi_tanggal', 'transaksi_detail', 'transaksi_nominal')
    list_per_page = 10

admin.site.register(Transaksi, TransaksiA)