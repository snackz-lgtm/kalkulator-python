# kalkulator-python
Pendahuluan

Kalkulator Sederhana adalah program berbasis terminal yang ditulis dengan Python. Program ini berfungsi melakukan operasi aritmetika dasar pada dua angka yang dimasukkan pengguna. Proyek ini juga menjadi latihan kolaborasi menggunakan Git dan GitHub.

Fitur Utama

Penjumlahan (+)
Pengurangan (-)
Perkalian (*)
Pembagian (/), dengan penanganan pembagian dengan nol
Validasi input yang bukan angka atau operator yang tidak dikenal
Dapat menghitung berulang kali sampai pengguna memilih keluar

#BRILIANA

```
flowchart TD
    A(["Mulai"]) --> B[/"Input angka pertama, operator, angka kedua"/]
    B --> C{"Input valid?"}
    C -- Tidak --> D[/"Tampilkan pesan kesalahan"/]
    D --> B
    C -- Ya --> E{"Operator / dan angka kedua = 0?"}
    E -- Ya --> F[/"Tampilkan: tidak bisa dibagi nol"/]
    E -- Tidak --> G["Hitung hasil"]
    G --> H[/"Tampilkan hasil"/]
    F --> I{"Hitung lagi?"}
    H --> I
    I -- Ya --> B
    I -- Tidak --> J(["Selesai"])
```
## Daftar Kontributor

| Nama | NIM | Akun GitHub | Peran |
| :--- | :--- | :--- | :--- |
| Briliana Wurangian | 260211060085 | https://github.com/brilianawurangain | Anggota |
| Hilery Assa | 260211060096 | https://github.com/zZhileryAss4 | Anggota |
| Nackanro Simon | 260211060107 | https://github.com/snackz-lqtm | Project Maintainer |
| Solafide Langi | 260211060108 | https://github.com/jetl-svg | Anggota |