import mysql.connector
from mysql.connector import Error
from datetime import datetime

class SistemPertanian:
    def __init__(self, host, user, password, database):
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.conn = None
        self.cursor = None
    
    def koneksi(self):
        """Membuat koneksi ke database"""
        try:
            self.conn = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database
            )
            self.cursor = self.conn.cursor()
            print("✓ Koneksi berhasil!")
            return True
        except Error as e:
            print(f"✗ Error koneksi: {e}")
            return False
    
    def buat_tabel(self):
        """Membuat tabel jika belum ada"""
        queries = [
            """CREATE TABLE IF NOT EXISTS petani (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nama VARCHAR(100) NOT NULL,
                lokasi VARCHAR(100),
                kontak VARCHAR(15),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )""",
            
            """CREATE TABLE IF NOT EXISTS jenis_tanaman (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nama VARCHAR(50) NOT NULL UNIQUE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )""",
            
            """CREATE TABLE IF NOT EXISTS hasil_panen (
                id INT AUTO_INCREMENT PRIMARY KEY,
                petani_id INT NOT NULL,
                tanaman_id INT NOT NULL,
                tanggal_panen DATE NOT NULL,
                jumlah_panen DECIMAL(10,2) NOT NULL,
                satuan VARCHAR(20) DEFAULT 'kg',
                harga_per_satuan DECIMAL(10,2),
                keterangan TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (petani_id) REFERENCES petani(id),
                FOREIGN KEY (tanaman_id) REFERENCES jenis_tanaman(id)
            )"""
        ]
        
        for query in queries:
            try:
                self.cursor.execute(query)
                self.conn.commit()
                print("✓ Tabel berhasil dibuat")
            except Error as e:
                print(f"✗ Error: {e}")
    
    def tambah_petani(self, nama, lokasi, kontak):
        """Menambah data petani"""
        try:
            query = "INSERT INTO petani (nama, lokasi, kontak) VALUES (%s, %s, %s)"
            self.cursor.execute(query, (nama, lokasi, kontak))
            self.conn.commit()
            print(f"✓ Petani '{nama}' berhasil ditambahkan!")
        except Error as e:
            print(f"✗ Error: {e}")
    
    def tambah_tanaman(self, nama_tanaman):
        """Menambah jenis tanaman"""
        try:
            query = "INSERT INTO jenis_tanaman (nama) VALUES (%s)"
            self.cursor.execute(query, (nama_tanaman,))
            self.conn.commit()
            print(f"✓ Tanaman '{nama_tanaman}' berhasil ditambahkan!")
        except Error as e:
            print(f"✗ Error: {e}")
    
    def tambah_hasil_panen(self, petani_id, tanaman_id, tanggal, jumlah, satuan, harga, keterangan):
        """Menambah data hasil panen"""
        try:
            query = """INSERT INTO hasil_panen 
                      (petani_id, tanaman_id, tanggal_panen, jumlah_panen, satuan, harga_per_satuan, keterangan) 
                      VALUES (%s, %s, %s, %s, %s, %s, %s)"""
            self.cursor.execute(query, (petani_id, tanaman_id, tanggal, jumlah, satuan, harga, keterangan))
            self.conn.commit()
            print("✓ Data hasil panen berhasil ditambahkan!")
        except Error as e:
            print(f"✗ Error: {e}")
    
    def lihat_semua_petani(self):
        """Menampilkan semua data petani"""
        try:
            query = "SELECT * FROM petani"
            self.cursor.execute(query)
            results = self.cursor.fetchall()
            
            if not results:
                print("Tidak ada data petani")
                return
            
            print("\n" + "="*60)
            print("DATA PETANI")
            print("="*60)
            for row in results:
                print(f"ID: {row[0]} | Nama: {row[1]} | Lokasi: {row[2]} | Kontak: {row[3]}")
            print("="*60 + "\n")
        except Error as e:
            print(f"✗ Error: {e}")
    
    def lihat_hasil_panen(self):
        """Menampilkan hasil panen dengan detail"""
        try:
            query = """SELECT hp.id, p.nama, jt.nama, hp.tanggal_panen, hp.jumlah_panen, 
                      hp.satuan, hp.harga_per_satuan, hp.keterangan
                      FROM hasil_panen hp
                      JOIN petani p ON hp.petani_id = p.id
                      JOIN jenis_tanaman jt ON hp.tanaman_id = jt.id
                      ORDER BY hp.tanggal_panen DESC"""
            self.cursor.execute(query)
            results = self.cursor.fetchall()
            
            if not results:
                print("Tidak ada data hasil panen")
                return
            
            print("\n" + "="*90)
            print("HASIL PANEN")
            print("="*90)
            for row in results:
                total = row[4] * row[6] if row[6] else 0
                print(f"ID: {row[0]} | Petani: {row[1]} | Tanaman: {row[2]}")
                print(f"  Tanggal: {row[3]} | Jumlah: {row[4]} {row[5]} | Harga: Rp {row[6]:,.0f}")
                print(f"  Total: Rp {total:,.0f} | Keterangan: {row[7]}")
                print("-"*90)
            print("="*90 + "\n")
        except Error as e:
            print(f"✗ Error: {e}")
    
    def laporan_pendapatan(self, bulan=None, tahun=None):
        """Laporan pendapatan pertanian"""
        try:
            if bulan and tahun:
                query = """SELECT p.nama, jt.nama, SUM(hp.jumlah_panen) as total_jumlah,
                          SUM(hp.jumlah_panen * hp.harga_per_satuan) as total_pendapatan
                          FROM hasil_panen hp
                          JOIN petani p ON hp.petani_id = p.id
                          JOIN jenis_tanaman jt ON hp.tanaman_id = jt.id
                          WHERE MONTH(hp.tanggal_panen) = %s AND YEAR(hp.tanggal_panen) = %s
                          GROUP BY p.nama, jt.nama"""
                self.cursor.execute(query, (bulan, tahun))
            else:
                query = """SELECT p.nama, jt.nama, SUM(hp.jumlah_panen) as total_jumlah,
                          SUM(hp.jumlah_panen * hp.harga_per_satuan) as total_pendapatan
                          FROM hasil_panen hp
                          JOIN petani p ON hp.petani_id = p.id
                          JOIN jenis_tanaman jt ON hp.tanaman_id = jt.id
                          GROUP BY p.nama, jt.nama"""
                self.cursor.execute(query)
            
            results = self.cursor.fetchall()
            
            print("\n" + "="*70)
            print("LAPORAN PENDAPATAN")
            print("="*70)
            total_keseluruhan = 0
            for row in results:
                print(f"Petani: {row[0]} | Tanaman: {row[1]}")
                print(f"  Total Panen: {row[2]:,.2f} kg | Pendapatan: Rp {row[3]:,.0f}")
                total_keseluruhan += row[3] if row[3] else 0
            print("-"*70)
            print(f"TOTAL PENDAPATAN: Rp {total_keseluruhan:,.0f}")
            print("="*70 + "\n")
        except Error as e:
            print(f"✗ Error: {e}")
    
    def tutup_koneksi(self):
        """Menutup koneksi database"""
        if self.cursor:
            self.cursor.close()
        if self.conn:
            self.conn.close()
            print("✓ Koneksi ditutup")


def main():
    # Konfigurasi database
    sistem = SistemPertanian(
        host="localhost",
        user="root",
        password="",  # Ganti dengan password MySQL Anda
        database="pertanian"
    )
    
    if not sistem.koneksi():
        return
    
    sistem.buat_tabel()
    
    # Menu interaktif
    while True:
        print("\n=== SISTEM MANAJEMEN HASIL PERTANIAN ===")
        print("1. Tambah Petani")
        print("2. Tambah Jenis Tanaman")
        print("3. Tambah Hasil Panen")
        print("4. Lihat Data Petani")
        print("5. Lihat Hasil Panen")
        print("6. Laporan Pendapatan")
        print("7. Keluar")
        
        pilihan = input("Pilih menu (1-7): ")
        
        if pilihan == "1":
            nama = input("Nama Petani: ")
            lokasi = input("Lokasi: ")
            kontak = input("Kontak: ")
            sistem.tambah_petani(nama, lokasi, kontak)
        
        elif pilihan == "2":
            nama_tanaman = input("Nama Tanaman: ")
            sistem.tambah_tanaman(nama_tanaman)
        
        elif pilihan == "3":
            try:
                sistem.lihat_semua_petani()
                petani_id = int(input("ID Petani: "))
                tanaman_id = int(input("ID Tanaman: "))
                tanggal = input("Tanggal Panen (YYYY-MM-DD): ")
                jumlah = float(input("Jumlah Panen: "))
                satuan = input("Satuan (kg/ton/kuintal): ") or "kg"
                harga = float(input("Harga per Satuan: "))
                keterangan = input("Keterangan: ")
                sistem.tambah_hasil_panen(petani_id, tanaman_id, tanggal, jumlah, satuan, harga, keterangan)
            except ValueError:
                print("✗ Input tidak valid!")
        
        elif pilihan == "4":
            sistem.lihat_semua_petani()
        
        elif pilihan == "5":
            sistem.lihat_hasil_panen()
        
        elif pilihan == "6":
            sistem.laporan_pendapatan()
        
        elif pilihan == "7":
            sistem.tutup_koneksi()
            print("Terima kasih!")
            break
        
        else:
            print("✗ Pilihan tidak valid!")


if __name__ == "__main__":
    main()