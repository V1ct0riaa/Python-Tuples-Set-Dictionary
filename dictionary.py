jadwal_kereta = [
    
    {
        "nomor_ka" : "100",
        "tujuan_akhir" : "Jakarta",
        "jam_keberangkatan" : "21",
        "harga" : 500000
    },

    {
        "nomor_ka" : "200",
        "tujuan_akhir" : "Jakarta",
        "jam_keberangkatan" : "21",
        "harga" : 350000
    },

    {
        "nomor_ka" : "250",
        "tujuan_akhir" : "Bandung",
        "jam_keberangkatan" : "23",
        "harga" : 320000
    },

    {
        "nomor_ka" : "300",
        "tujuan_Akhir" : "Jakarta",
        "jam_keberangkatan" : "22",
        "harga" : 240000
    }

]

ka_eksekutif = []
ka_bisnis = []
ka_ekonomi = []

for nomor in jadwal_kereta:
    nomor_ka = nomor["nomor_ka"]
    if nomor_ka[0] == "1":
        ka_eksekutif.append(nomor)
    elif nomor_ka[0] == "2":
        ka_bisnis.append(nomor)
    elif nomor_ka[0] == "3":
        ka_ekonomi.append(nomor)


print(ka_eksekutif)
print(ka_bisnis)
print(ka_ekonomi)

