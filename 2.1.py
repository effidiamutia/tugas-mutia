# list kosong
list_kosong = []

# list yang berisi kumpulan string
list_buah = ['Pisang', 'Nanas', 'Melon', 'Durian']

# list yang berisi kumpulan integer
list_nilai = [80, 70, 90, 60]

# list campuran
list_jawaban = [150, 33.33, 'presiden sukarno', False]

print('list_kosong:', list_kosong)
print('list_buah:', list_buah)
print('list_nilai:', list_nilai)
print('list_jawaban:', list_jawaban)

print(list_buah[0:1])
print(list_buah[0:2])
print(list_buah[1:3])

list_buah = ['pisang' , 'Nanas', 'Melon',' Durian' ]
print(list_buah)
# ubah data pertama
list_buah[0] = 'Jeruk'
print(list_buah)
# ubah data terakhir
list_buah[-1] = 'Mangga'
print(list_buah)

# ubah data data, range
list_buah[1:3] = ['Naga', 'Pepaya']
print(list_buah)

# tambah data di belakang list
list_buah.append('Sirsak')
print(list_buah)

# tambbah data di awal list
list_buah.insert(2, 'Manggis')
print(list_buah)







 