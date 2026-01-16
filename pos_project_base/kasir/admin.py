from django.contrib import admin
from django.utils.html import mark_safe, format_html
from django.urls import reverse
from django.conf import settings # <--- WAJIB IMPORT INI
from .models import Menu, Transaksi, DetailTransaksi

@admin.register(Menu)
class MenuAdmin(admin.ModelAdmin):
    # 'gambar' sekarang adalah teks biasa, tapi preview_gambar akan merender fotonya
    list_display = ('id', 'nama', 'harga', 'kategori', 'gambar', 'preview_gambar')
    list_display_links = ('id', 'preview_gambar')
    list_editable = ('nama', 'harga', 'kategori', 'gambar') 
    list_filter = ('kategori',)
    search_fields = ('nama',)

    def preview_gambar(self, obj):
        if obj.gambar:
            # LOGIKA BARU: Gabungkan URL Static + Nama File
            # Asumsi: Gambar kamu taruh di folder static/
            # Jika di folder static/images/, ubah jadi: f"{settings.STATIC_URL}images/{obj.gambar}"
            
            full_path = f"{settings.STATIC_URL}{obj.gambar}"
            
            return mark_safe(f'<img src="{full_path}" width="50" height="50" style="object-fit:cover; border-radius: 4px; border: 1px solid #ccc;" />')
        return "No Image"
    
    preview_gambar.short_description = "Preview"

# ... (Bagian TransaksiAdmin dan DetailTransaksiAdmin sama seperti sebelumnya) ...
@admin.register(Transaksi)
class TransaksiAdmin(admin.ModelAdmin):
    list_display = ('id', 'tanggal', 'total_bayar', 'tombol_hapus')
    ordering = ('-tanggal',)

    def tombol_hapus(self, obj):
        url = reverse('admin:kasir_transaksi_delete', args=[obj.id])
        return format_html(
            '<a href="{}" style="background-color: #d9534f; color: white; padding: 5px 10px; border-radius: 5px; text-decoration: none;">Hapus</a>',
            url
        )
    tombol_hapus.short_description = "Aksi"

@admin.register(DetailTransaksi)
class DetailTransaksiAdmin(admin.ModelAdmin):
    list_display = ('transaksi', 'menu', 'jumlah', 'subtotal')