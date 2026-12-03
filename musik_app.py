import sqlite3

# 1. Koneksi & Buat Tabel Database
def hubungkan_db():
    conn = sqlite3.connect('playlist_musik.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS lagu (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            judul TEXT NOT NULL,
            artis TEXT NOT NULL,
            genre TEXT NOT NULL,
            tahun INTEGER
        )
    ''')
    conn.commit()
    return conn

# 2. Tambah Lagu (CREATE)
def tambah_lagu(judul, artis, genre, tahun):
    conn = hubungkan_db()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO lagu (judul, artis, genre, tahun) VALUES (?, ?, ?, ?)", 
                   (judul, artis, genre, tahun))
    conn.commit()
    conn.close()
    print(f"\n[Sukses] Lagu '{judul}' oleh {artis} ditambahkan ke playlist!")

# 3. Lihat & Cari Lagu (READ & SEARCH)
def cari_lagu(kata_kunci=""):
    conn = hubungkan_db()
    cursor = conn.cursor()
    if kata_kunci:
        # Mencari berdasarkan judul atau nama artis
        cursor.execute("SELECT * FROM lagu WHERE judul LIKE ? OR artis LIKE ?", 
                       ('%' + kata_kunci + '%', '%' + kata_kunci + '%'))
    else:
        cursor.execute("SELECT * FROM lagu")
    
    hasil = cursor.fetchall()
    conn.close()
    
    print("\n--- DAFTAR PLAYLIST LAGU ---")
    if not hasil:
        print("Belum ada lagu atau pencarian tidak ditemukan.")
    else:
        for row in hasil:
            print(f"ID: {row[0]} | {row[1]} - {row[2]} | Genre: {row[3]} ({row[4]})")
    print("----------------------------\n")

# 4. Edit Info Lagu (UPDATE)
def edit_lagu(id_lagu, judul_baru, artis_baru, genre_baru, tahun_baru):
    conn = hubungkan_db()
    cursor = conn.cursor()
    cursor.execute('''
        UPDATE lagu 
        SET judul = ?, artis = ?, genre = ?, tahun = ? 
        WHERE id = ?
    ''', (judul_baru, artis_baru, genre_baru, tahun_baru, id_lagu))
    conn.commit()
    
    if cursor.rowcount > 0:
        print(f"\n[Sukses] Data lagu ID {id_lagu} berhasil diperbarui!")
    else:
        print(f"\n[Gagal] Lagu dengan ID {id_lagu} tidak ditemukan.")
    conn.close()

# 5. Hapus Lagu (DELETE)
def hapus_lagu(id_lagu):
    conn = hubungkan_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM lagu WHERE id = ?", (id_lagu,))
    conn.commit()
    
    if cursor.rowcount > 0:
        print(f"\n[Sukses] Lagu ID {id_lagu} dihapus dari playlist!")
    else:
        print(f"\n[Gagal] Lagu dengan ID {id_lagu} tidak ditemukan.")
    conn.close()

# Menu Utama
def menu():
    while True:
        print("=== APLIKASI PLAYLIST MUSIK ===")
        print("1. Tambah Lagu Baru")
        print("2. Lihat Semua Lagu")
        print("3. Cari Lagu (Judul / Artis)")
        print("4. Edit Data Lagu")
        print("5. Hapus Lagu")
        print("6. Keluar")
        
        pilihan = input("Pilih menu (1-6): ")
        
        if pilihan == '1':
            judul = input("Judul Lagu: ")
            artis = input("Nama Artis/Band: ")
            genre = input("Genre (Pop, Rock, Jazz, dll): ")
            tahun = int(input("Tahun Rilis: "))
            tambah_lagu(judul, artis, genre, tahun)
        elif pilihan == '2':
            cari_lagu()
        elif pilihan == '3':
            keyword = input("Masukkan judul lagu atau nama artis: ")
            cari_lagu(keyword)
        elif pilihan == '4':
            cari_lagu()
            id_l = int(input("Masukkan ID lagu yang akan diedit: "))
            judul = input("Judul Baru: ")
            artis = input("Artis Baru: ")
            genre = input("Genre Baru: ")
            tahun = int(input("Tahun Baru: "))
            edit_lagu(id_l, judul, artis, genre, tahun)
        elif pilihan == '5':
            cari_lagu()
            id_l = int(input("Masukkan ID lagu yang akan dihapus: "))
            hapus_lagu(id_l)
        elif pilihan == '6':
            print("Sampai jumpa! Selamat mendengarkan musik.")
            break
        else:
            print("Pilihan tidak valid.\n")

if __name__ == "__main__":
    menu()
