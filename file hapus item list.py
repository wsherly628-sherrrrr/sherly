list_angka = [6, 2, 3, 4, 8]
print(list_angka)
# hapus satu angka dibelakang
angka_yang_terhapus = list_angka.pop()
print ('angka yang terhapus:', angka_yang_terhapus)
print(list_angka)
# list yang berisi perkumpulan string
list_buah =['pisang','nanas', 'melon','durian']
print(list_buah)
# hapus item pertama dengan nilai 'jambu
list_buah.remove('durian')
print(list_buah)
list_buah = ['mangga', 'jeruk', 'jambu', 'pepaya']
print(list_buah)
del list_buah[1]
print(list_buah)
del list_buah[0:2]
print(list_buah)