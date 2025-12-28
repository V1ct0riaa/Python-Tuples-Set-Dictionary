# Fungsi untuk membuat jadwal dari input user
def membuat_jadwal():

    schedule = []

    print("Selamat datang! Silakan masukkan jadwal KA: \n")
    while True:

        # Input dari user
        user_input = input()

        if user_input.lower() == "selesai":
            break

        # Split berdasarkan spasi
        parts = user_input.split()

        # Membuat dictionary baru untuk jadwal kereta
        jadwal_kereta = {
            "nomor_ka" : parts[0],
            "tujuan_akhir" : parts[1],
            "jam_keberangkatan" : int(parts[2]),
            "harga" : int(parts[3])
        }

        schedule.append(jadwal_kereta)

    return schedule

# Fungsi untuk menampilkan tujuan akhir dari KA
def info_tujuan(jadwal):

    tujuan_akhir = set()

    for tujuan in jadwal:
        tujuan_akhir.add(tujuan["tujuan_akhir"])

    return tujuan_akhir

# Fungsi untuk menampilkan tujuan kelas KA
def tujuan_kelas(input,jadwal):
    # input itu dari user_input dan jadwal dari jadwal yang udah dibikin dari membuat_jadwal()
    # inputnya bentuknya : TUJUAN_KELAS (index 0) tujuan_akhir(index 1) kelas_kereta(index 2) 

    input_tujuan_akhir = input[1]
    input_kelas_kereta = input[2]

    # <tujuan_akhir> <kelas_kereta>
    # KA 1xx : eksekutif
    # KA 2xx : bisnis
    # KA 3xx : ekonomi

    # Kalo ga ketemu jadwal print Tidak ada jadwal KA yang sesuai.
    # Samain dengan jadwal yang ada 

    if input_kelas_kereta == "Eksekutif":
        input_kelas_kereta = "1"
    elif input_kelas_kereta == "Bisnis":
        input_kelas_kereta = "2"
    elif input_kelas_kereta == "Ekonomi":
        input_kelas_kereta = "3"

    ka_pilihan = []
    for ka in jadwal:
        nomor_ka = ka['nomor_ka'][0]
        tujuan_akhir_ka = ka['tujuan_akhir']
        if nomor_ka == input_kelas_kereta and tujuan_akhir_ka == input_tujuan_akhir:
            ka_pilihan.append(ka)
            print(f"KA {ka['nomor_ka']} berangkat pukul {ka['jam_keberangkatan']} dengan harga tiket {ka['harga']}") 

    if len(ka_pilihan) == 0:
        print ("TIdak ada jadwal KA yang sesuai")

    return ka_pilihan


# Fungsi untuk mencari jadwal 
def tujuan_jam():

    # TUJUAN_JAM <tujuan_akhir> <jam_keberangkatan>



    return None

jadwal_semua = membuat_jadwal()

print(
    "Perintah yang tersedia:\n1. INFO_TUJUAN\n2. TUJUAN_KELAS <tujuan_akhir> <kelas_kereta>\n3. TUJUAN_JAM <tujuan_akhir> <jam_keberangkatan>\n4. EXIT"
)

while True:
    user_input = input("Masukkan perintah: ")
    if user_input == "INFO_TUJUAN":
        a = info_tujuan(jadwal_semua)
        print(a)
    elif user_input.startswith("TUJUAN_KELAS"):
        temp = user_input.split()
        if len(temp) < 2:
            print("Perintah yang dimasukkan tidak valid")
        else:
            b = tujuan_kelas(temp, jadwal_semua)
    elif user_input == 3:
        tujuan_jam()
    elif user_input == "EXIT":
        print("Terima kasih sudah menggunakan program ini!")
        break







