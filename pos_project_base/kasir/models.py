from django.db import models

class Menu(models.Model):
    nama = models.CharField(max_length=100)
    harga = models.IntegerField()
    kategori = models.CharField(max_length=50, default='Makanan', choices=[('Makanan', 'Makanan'), ('Minuman', 'Minuman')])
    
    # Kita cuma simpan nama filenya saja (cth: nasi_goreng.jpg)
    gambar = models.CharField(max_length=200, blank=True, null=True, help_text="Tulis nama file gambar yang ada di folder static (cth: nasi.jpg)")

    def __str__(self):
        return self.nama

# ... (Model Transaksi dan DetailTransaksi biarkan sama) ...
class Transaksi(models.Model):
    tanggal = models.DateTimeField(auto_now_add=True)
    total_bayar = models.IntegerField(default=0)
    def __str__(self): return f"Transaksi {self.id}"

class DetailTransaksi(models.Model):
    transaksi = models.ForeignKey(Transaksi, on_delete=models.CASCADE)
    menu = models.ForeignKey(Menu, on_delete=models.CASCADE)
    jumlah = models.IntegerField()
    subtotal = models.IntegerField()