# Program sederhana sistem billing parkir by Moch. Iqbal Az-Zahir (124450052)

"""
Soal menceritakan bahwa ada sebuah gedung parkir yang menerapkan
sistem tarif parkir berdasarkan jenis kendaraan dan lama parkir (dalam jam):
- Motor: Rp3.000
- Mobil: Rp5.000
- Truk: Rp8.000
dengan aturan tambahan : Jika waktu parkir lebih dari 5 jam, 
maka motor diberi diskon 10% total tarif, mobil tidak dapat diskon,
truk dikenakan biaya tambahan sebesar Rp20.000. Tarif maksimal per kendaraan
per hari adalah: motor Rp20.000, mobil: Rp35.000, truk: Rp60.000.

Soal menginstruksikan bahwa inputnya yaitu jenis kendaraan (Motor, Mobil, atau Truk)
kemudian lama parkir (dalam jam, bilangan bulat positif)

Lalu, untuk Outputnya yaitu:
- Jenis kendaraan
- Lama parkir
- Tarif sebelum diskon/biaya tambahan
- Diskon
- Biaya tambahan
- Tarif akhir (setelah diskon/biaya tambahan, dan dibatasi oleh tarif maksimal)
"""

hrg_parkir_motor = 3000
hrg_parkir_mobil = 5000
hrg_parkir_truk = 8000

print("Sistem billing parkir by Moch. Iqbal Az-Zahir")

while True:
    print("Jenis Kendaraan")
    print("1. Motor : Rp3.000/jam")
    print("2. Mobil : Rp5.000/jam")
    print("3. Truk : Rp8.000/jam")
    print("4. Keluar")
    jenis_kendaraan = int(input("Masukkan jenis kendaraan ('1'/'2'/'3') tanpa petik, hanya angka* : "))
    
    if jenis_kendaraan == 1 :
        lama_parkir = int(input("Masukkan lama parkir (dalam jam) : "))
        total_hrg_parkir_motor = hrg_parkir_motor*lama_parkir
        if lama_parkir > 5 :
            if total_hrg_parkir_motor < 20000 :
                print("Tarif parkir motor yang harus anda bayar selama ", lama_parkir, " jam : Rp", total_hrg_parkir_motor)
                diskon_tarif_motor = total_hrg_parkir_motor*0.1
                diskon_tarif_motor_int = int(diskon_tarif_motor)
                print("Selamat anda mendapatkan diskon parkir 10% dari total tarif")
                print("Total diskon parkir ", lama_parkir, " jam : Rp", diskon_tarif_motor_int)
                hrg_after_diskon = total_hrg_parkir_motor - diskon_tarif_motor
                hrg_after_diskon_int = int(hrg_after_diskon)
                print("Tarif parkir motor yang harus dibayar selama ", lama_parkir, " jam : Rp", hrg_after_diskon_int)
            elif total_hrg_parkir_motor > 20000 :
                total_hrg_parkir_motor = 20000
                diskon_tarif_motor = total_hrg_parkir_motor*0.1
                diskon_tarif_motor_int = int(diskon_tarif_motor)
                print("Selamat anda mendapatkan diskon parkir 10'%' dari total tarif")
                print("Total diskon parkir motor", lama_parkir, " jam : Rp", diskon_tarif_motor_int)
                hrg_after_diskon = total_hrg_parkir_motor - diskon_tarif_motor
                hrg_after_diskon_int = int(hrg_after_diskon)
                print("Tarif parkir motor yang harus dibayar selama ", lama_parkir, " jam : Rp", hrg_after_diskon_int)
            break
        elif lama_parkir > 0 :
            print("Tarif parkir motor yang harus anda bayar selama ", lama_parkir, " jam : Rp", total_hrg_parkir_motor)
            break
        else :
            print("Coba yang benar masukkan lama parkirnya")
    elif jenis_kendaraan == 2:
        lama_parkir = int(input("Masukkan lama parkir (dalam jam) : "))
        total_hrg_parkir_mobil = hrg_parkir_mobil*lama_parkir
        if lama_parkir > 5 :
            print("Sayangnya walaupun lebih dari 5 jam, tarif mobil tidak mendapatkan diskon")
            if total_hrg_parkir_mobil > 35000 :
                total_hrg_parkir_mobil = 35000
                print("Tarif parkir mobil yang harus anda bayar selama ", lama_parkir, " jam : Rp", total_hrg_parkir_mobil)
            break
        elif lama_parkir > 0 :
            print("Tarif parkir mobil yang harus anda bayar selama ", lama_parkir, " jam : Rp", total_hrg_parkir_mobil)
            break
        else :
            print("Coba yang benar masukkan lama parkirnya")
    elif jenis_kendaraan == 3:
        lama_parkir = int(input("Masukkan lama parkir (dalam jam) : "))
        total_hrg_parkir_truk = hrg_parkir_truk*lama_parkir
        if lama_parkir > 5 :
            print("Karena kendaraan anda parkir lebih dari 5 jam maka anda dikenakan tarif tambahan sebesar Rp.20.000")
            biaya_tambahan_truk = total_hrg_parkir_truk + 20000
            if biaya_tambahan_truk > 60000 :
                biaya_tambahan_truk = 60000
                print("Tarif parkir truk sebelum biaya tambahan dengan waktu ", lama_parkir, " jam : Rp", biaya_tambahan_truk)
                print("Tarif parkir truk setelah biaya tambahan yang harus anda bayar selama ", lama_parkir, " jam : Rp", biaya_tambahan_truk)
            else :
                print("Tarif parkir truk sebelum biaya tambahan dengan waktu ", lama_parkir, " jam : Rp", total_hrg_parkir_truk)
                print("Tarif parkir truk setelah biaya tambahan yang harus anda bayar selama ", lama_parkir, " jam : Rp", biaya_tambahan_truk)
            break
        elif lama_parkir > 0 :
            print("Tarif parkir truk harus anda bayar selama ", lama_parkir, " jam : Rp", total_hrg_parkir_truk)
            break
        else :
            print("Coba yang benar masukkan lama parkirnya")         
    elif jenis_kendaraan == 4:
        print("Keluar dari program")
        break
    else :
        print("Pilih sesuai yang ada di list jenis kendaraan ya, Terima kasih...")
        break
        
            
            
    