donasi = {}

def tampilkan_donasi():    
    if not donasi:
        print("\nBelum ada donasi tercatat.")
        return
    else:
        print("\n=== DAFTAR DONASI ===")
        for nama, data in donasi.items():
            print(f"{nama}: Rp {data[0]:,} | Kategori: {data[1]} | Metode: {data[2]} | Tanggal: {data[3]}")

def tambah_donasi(): 
    while True: 
        nama = input("Masukkan nama donatur: ")
        if not nama.replace(" ", "").isalpha():
            print("Nama hanya boleh huruf dan tidak boleh kosong!")
            continue
        if nama in donasi:
            print("Nama sudah ada! Gunakan update.")
            continue
        break

    while True: 
        jumlah = input("Masukkan jumlah donasi (Rp): ")
        try:
            jumlah = int(jumlah) 
        except:
            print("Nominal harus berupa angka tanpa simbol!")
            continue

        if jumlah < 0:
            print("Nominal tidak boleh minus!")
            continue
        elif jumlah <= 100:
            print("Nominal tidak boleh kurang dari Rp.100, coba lagi!")
            continue
        break

    while True: 
        tgl = input("Masukkan tanggal (1-31): ")
        if not tgl.isdigit():
            print("Tanggal hanya boleh angka!")
            continue

        tgl = int(tgl)
        if not (1 <= tgl <= 31):
            print("Tanggal harus 1-31!")
            continue
        break

    while True: 
        bln = input("Masukkan bulan (1-12): ")
        if not bln.isdigit():
            print("Bulan hanya boleh angka!")
            continue

        bln =  int(bln)
        if not (1<= bln <=12):
            print("Bulan harus 1-12")
            continue
        break

    tanggal = f"{tgl}-{bln}-2025"   

    kategori_pilihan = {
        "1": "Bencana Alam",
        "2": "Pendidikan",
        "3": "Sosial",
        "4": "Pembangunan"
    }

    print("\nPilih kategori:")
    print("1. Bencana Alam")
    print("2. Pendidikan")
    print("3. Sosial")
    print("4. Pembangunan")

    while True: 
        p = input("Pilih kategori (1-4): ")
        if p not in kategori_pilihan:
            print("Pilihan tidak valid!")
            continue
        kategori = kategori_pilihan[p]
        break

    metode_pilihan = {
        "1": "Transfer Bank",
        "2": "E-Wallet",
        "3": "QRIS"
    }

    print("\nPilih metode:")
    print("1. Transfer Bank")
    print("2. E-Wallet")
    print("3. QRIS")

    while True: 
        m = input("Pilih metode (1-3): ")
        if m not in metode_pilihan:
            print("Pilihan tidak valid!")
            continue
        metode = metode_pilihan[m]
        break

    donasi[nama] = [jumlah, kategori, metode, tanggal]
    print("Donasi berhasil ditambahkan!")

def cari_donasi():
    if not donasi:
        print("Belum ada daftar donasi tersimpan.")
        return

    while True:
        nama = input("Masukkan nama donatur yang ingin dicari: ")
        
        if nama not in donasi:
            print("Tidak ditemukan.")

            while True:
                pilihan = input("Lanjut mencari? (y/0): ").lower()
                
                if pilihan == "0":
                    return 
                elif pilihan == "y":
                    break   
                else:
                    print("Pilihan tidak valid! Masukkan 'y' untuk lanjut atau '0' untuk batal.")
                    
        else:
            data = donasi[nama]
            print("\nDitemukan:", f"{nama}: Rp {data[0]:,} | Kategori: {data[1]} | Metode: {data[2]} | Tanggal: {data[3]}")
            break 

def update_donasi(): 
    if not donasi:
        print("Belum ada daftar donasi tersimpan.")
        return

    while True:
        nama = input("Masukkan nama donatur yang akan diperbarui: ")
        if nama not in donasi:
            print("Donatur tidak ada, coba lagi!")
            continue 
        break

    while True: 
        jumlah_baru = input("Masukkan jumlah donasi baru: ")

        try:
            jumlah_baru = int(jumlah_baru)
        except:
            print("Jumlah harus berupa angka!")
            continue

        if jumlah_baru <= 0:
            print("Nominal tidak boleh minus atau nol!")
            continue
        elif jumlah_baru < 100:
            print("Nominal tidak boleh kurang dari Rp.100!")
            continue
        break

    while True: 
        tgl_baru = input("Masukkan tanggal baru (1-31): ")

        try:
            tgl_baru = int(tgl_baru)
        except:
            print("Tanggal harus berupa angka!")
            continue

        tgl_baru = int(tgl_baru)
        if not (1 <= tgl_baru <= 31):
            print("Tanggal harus 1-31!")
            continue
        break

    while True: 
        bln_baru = input("Masukkan bulan baru (1-12): ")

        if not bln_baru.isdigit():
            print("Bulan hanya boleh angka!")
            continue

        bln_baru =  int(bln_baru)
        if not (1<= bln_baru <=12):
            print("Bulan harus 1-12")
            continue
        break


    donasi[nama][0] = jumlah_baru
    donasi[nama][3]= f"{tgl_baru}-{bln_baru}-2025" 
    print("Donasi berhasil diperbarui!")

def hapus_donasi(): 
    if not donasi:
        print("\nBelum ada donasi tercatat.")
        return

    while True:
        nama = input("Masukkan nama donatur yang ingin dihapus: ")
        if not nama.replace(" ", "").isalpha():
            print("Nama tidak boleh kosong dan tidak boleh angka!")
            continue
        if nama not in donasi:
            print("Nama tidak ditemukan!")
            continue

        konfirmasi = input(f"Yakin ingin menghapus donasi dari {nama}? (y/n): ").lower()
        if konfirmasi == "y":
            del donasi[nama]
            print(f"Donasi dari {nama} berhasil dihapus.")
        else:
            print("\nBatal menghapus.")
        break

def total_donasi():
    if not donasi:
        print("\nBelum ada donasi tercatat.")
        return

    total_kategori = {
        "Bencana Alam": 0,
        "Pendidikan": 0,
        "Sosial": 0,
        "Pembangunan": 0
    }

    for nama, data in donasi.items():
        jumlah = data[0]
        kategori = data[1]
        total_kategori[kategori] += jumlah

    print("\n=== TOTAL DONASI PER KATEGORI ===")
    for kategori, total in total_kategori.items():
        print(f"{kategori:<15} : Rp {total:,}")

    total = 0
    for data in donasi.values():
        total = total + data[0]
    
    print("\n=== TOTAL DONASI MASUK ===")
    print(f"total keseluruhan donasi: Rp {total:,}")

def sorting_donasi(): 
    if not donasi:
        print("Belum ada donasi tercatat.")
        return

    print("\n=== PILIH JENIS SORTING ===") 
    print("1. Berdasarkan Nama Donatur")
    print("2. Berdasarkan Nominal Donasi")
    print("3. Berdasarkan Kategori Donasi")
    print("4. Berdasarkan Tanggal Donasi (tgl-bln-thn)")

    while True:
        jenis = input("Pilih jenis sorting (1-4): ")
        if jenis not in ["1", "2", "3", "4"]:
            print("Pilihan tidak valid!")
            continue
        break

    print("\nUrutan:")
    print("1. Ascending (A-Z / kecil ke besar)")
    print("2. Descending (Z-A / besar ke kecil)")

    while True:
        urut = input("Pilih (1-2): ")
        if urut not in ["1", "2"]:
            print("Pilihan tidak valid!")
            continue
        urut_descending = (urut == "2")
        break

    if jenis == "1":
        hasil = sorted(donasi.items(), key=lambda x: x[0], reverse=urut_descending)
    elif jenis == "2":
        hasil = sorted(donasi.items(), key=lambda x: x[1][0], reverse=urut_descending)
    elif jenis == "3":
        hasil = sorted(donasi.items(), key=lambda x: x[1][1], reverse=urut_descending)
    elif jenis == "4":
        hasil = sorted(donasi.items(), key=lambda x: tuple(map(int, x[1][3].split("-")))[::-1], reverse=urut_descending)

    print("\n=== HASIL SORTING ===")
    for nama, data in hasil:
        print(f"{nama}: Rp {data[0]:,} | {data[1]} | {data[2]} | {data[3]}")

def kwitansi(): 
    if not donasi:
        print("\nBelum ada donasi tercatat.")
        return

    while True:
        nama = input("Masukkan nama donatur untuk mencetak kwitansi: ")

        if not nama.replace(" ", "").isalpha():
            print("Nama tidak boleh kosong dan tidak boleh mengandung angka!")
            continue

        if nama not in donasi:
            print("Nama tidak ditemukan, coba lagi!")
            continue
        break 

    jumlah, kategori, metode, tanggal = donasi[nama]

    print("\n=== BUKTI DONASI ===")
    print(f"Nama Donatur     : {nama}")
    print(f"Total Donasi     : Rp {jumlah:,}")
    print(f"Kategori Donasi  : {kategori}")
    print(f"Metode Pembayaran: {metode}")
    print(f"Tanggal Donasi   : {tanggal}")
    print("======================\n")

def hitung_per_metode(): 
    print("\n=== TOTAL PER-METODE BAYAR ===")
    if not donasi:
        print("\nBelum ada donasi tercatat.")
        return
    
    metode_list = ["Transfer Bank", "E-Wallet", "QRIS"]
    
    for metode in metode_list: 
        total = 0
        
        for data in donasi.values():  
            if data[2] == metode:
                total += data[0]
        
        print(f"{metode}: Rp {total:,}")

def menu():
    while True:
        print(" ")
        print(" "*13 + "Bantu.In ")
        print(" "*6 + "Platform Donasi Online")
        print("="*35)
        print("1.  Tampilkan Donasi")
        print("2.  Tambah Donasi Baru")
        print("3.  Cari Donasi")
        print("4.  Update Donasi")
        print("5.  Hapus Donasi")
        print("6.  Total Donasi Keseluruhan")
        print("7.  Sorting Donasi")
        print("8.  Cetak Kwitansi")
        print("9.  Total Per-Metode Bayar")
        print("10. Keluar dari Program")
        print("="*35)
        print(" ")

        pilihan = input("Pilih menu (1-10): ")

        if pilihan == "1": 
            tampilkan_donasi()
        elif pilihan == "2":
            tambah_donasi()
        elif pilihan == "3":
            cari_donasi()
        elif pilihan == "4":
            update_donasi()
        elif pilihan == "5":
            hapus_donasi()
        elif pilihan == "6":
            total_donasi()
        elif pilihan == "7":
            sorting_donasi()
        elif pilihan == "8":
            kwitansi()
        elif pilihan == "9":
            hitung_per_metode()
        elif pilihan == "10":
            print("Keluar dari program....")
            break
        else:
            print("Pilihan tidak valid.")
            continue
menu()