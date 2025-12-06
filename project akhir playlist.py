import os
import sys
import time

DEFAULT_SONGS = {
    "Rock": {
        1: ("Believer", "Imagine Dragons", 4, None),
        2: ("Hysteria", "Muse", 5, None),
        3: ("In The End", "Linkin Park", 4, None),
        4: ("Chop Suey", "SOAD", 3, None),
        5: ("Numb", "Linkin Park", 3, None)
    },
    "Pop": {
        6: ("Shape of You", "Ed Sheeran", 4, None),
        7: ("Perfect", "Ed Sheeran", 4, None),
        8: ("Love Story", "Taylor Swift", 3, None),
        9: ("Levitating", "Dua Lipa", 3, None),
        10: ("As It Was", "Harry Styles", 3, None)
    },
    "Ballad": {
        11: ("Fix You", "Coldplay", 5, None),
        12: ("Someone You Loved", "Lewis Capaldi", 4, None),
        13: ("All of Me", "John Legend", 4, None),
        14: ("When I Was Your Man", "Bruno Mars", 3, None),
        15: ("Say Something", "A Great Big World", 3, None)
    }
}

users = {"admin": "admin123"}
roles = {"admin": "admin"}
playlists = {}
favorites = {}
history = {}
songs = {}
ratings = {}
user_playlists = {}

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def pause(p="Tekan Enter untuk kembali..."):
    input(p)

def init_data():
    global songs
    songs = {
        genre: {sid: song for sid, song in mapping.items()}
        for genre, mapping in DEFAULT_SONGS.items()
    }

def password_valid(pw):
    if len(pw) < 8:
        print("Minimal 8 karakter.")
        return False
    if not any(c.isalpha() for c in pw) or not any(c.isdigit() for c in pw):
        print("Harus mengandung huruf & angka.")
        return False
    return True

def find_song_by_id(song_id):
    for g, m in songs.items():
        if song_id in m:
            return m[song_id]
    return None

def next_song_id():
    ids = []
    for m in songs.values():
        ids.extend(m.keys())
    return max(ids) + 1 if ids else 1

def register():
    clear()
    print("=== REGISTER ===")

    while True:
        u = input("Username: ").strip()
        if u == "":
            print("Tidak boleh kosong.")
        elif u.lower() == "admin":
            print("Tidak boleh membuat username 'admin'")
        elif u in users:
            print("Username sudah dipakai.")
        else:
            break

    while True:
        pw = input("Password: ")
        if password_valid(pw):
            break

    users[u] = pw
    roles[u] = "user"
    playlists[u] = []
    favorites[u] = set()
    history[u] = []
    user_playlists[u] = {}

    print(f"Akun '{u}' berhasil dibuat.")
    pause()

def login():
    clear()
    print("=== LOGIN ===")
    u = input("Username: ").strip()

    if u not in users:
        print("Tidak ada akun.")
        pause()
        return None

    for attempt in range(3):
        pw = input("Password: ")
        if pw == users[u]:
            print("Login berhasil.")
            pause()
            return u
        print("Salah password.")

    print("Login gagal.")
    pause()
    return None

def admin_menu(u):
    while True:
        clear()
        print(f"=== MENU ADMIN ({u}) ===")
        print("1. Lihat semua lagu")
        print("2. Tambah lagu")
        print("3. Hapus lagu")
        print("4. Lihat playlist user")
        print("5. Statistik rating")
        print("6. Logout")

        c = input("Pilih: ")
        if c == "1":
            clear(); display_songs(); pause()
        elif c == "2":
            add_song_admin()
        elif c == "3":
            remove_song_admin()
        elif c == "4":
            clear()
            for user in user_playlists:
                if user_playlists[user]:
                    print(f"\n=== USER: {user} ===")
                    for nama, songs_list in user_playlists[user].items():
                        print(f"\n--- Playlist: {nama} ---")
                        if not songs_list:
                            print("  (kosong)")
                        else:
                            for sid in songs_list:
                                s = find_song_by_id(sid)
                                if s:
                                    print(f"  - {s[0]} - {s[1]}")
            pause()
        elif c == "5":
            clear(); display_rating_stats(); pause()
        elif c == "6":
            break

def add_song_admin():
    clear()
    print("=== TAMBAH LAGU ===")

    print("Genre yang tersedia:", ", ".join(songs.keys()))
    g_input = input("Genre: ").strip()
    
    g = None
    for genre in songs.keys():
        if genre.lower() == g_input.lower():
            g = genre
            break
    
    if g is None:
        print("Genre tidak valid. Pilih dari genre yang tersedia.")
        pause()
        return
    
    t = input("Judul: ").strip()
    a = input("Penyanyi: ").strip()

    try:
        d = int(input("Durasi (menit, min 3 - maks 5): "))
    except:
        print("Harus angka."); pause(); return

    if d < 3:
        print("Durasi minimal 3 menit.")
        pause()
        return
    
    if d > 5:
        print("Durasi maksimal 5 menit.")
        pause()
        return

    sid = next_song_id()
    now = time.strftime("%A, %d/%m/%Y - %H:%M:%S")
    songs[g][sid] = (t, a, d, now)

    print(f"Ditambahkan ID {sid}")
    print(f"Waktu ditambahkan: {now}")
    pause()

def remove_song_admin():
    clear()
    print("=== HAPUS LAGU ===")
    display_songs()

    try:
        sid = int(input("ID lagu: "))
    except:
        print("Harus angka."); pause(); return

    for g in songs:
        if sid in songs[g]:
            del songs[g][sid]

            for u in playlists: playlists[u] = [x for x in playlists[u] if x != sid]
            for u in favorites: favorites[u].discard(sid)
            for u in history: history[u] = [x for x in history[u] if x != sid]
            ratings.pop(sid, None)

            print("Lagu dihapus.")
            pause()
            return

    print("ID tidak ditemukan.")
    pause()

def display_rating_stats():
    if not ratings:
        print("Belum ada rating."); return
    for sid, v in ratings.items():
        s = find_song_by_id(sid)
        if s:
            avg = sum(v)/len(v)
            print(f"{s[0]} - {s[1]} : {avg:.2f}")

def user_menu(u):
    while True:
        clear()
        print(f"=== MENU USER ({u}) ===")
        print("1. Lihat lagu")
        print("2. Play lagu")
        print("3. Buat playlist")
        print("4. Tambah ke playlist")
        print("5. Lihat semua playlist")
        print("6. Play playlist")
        print("7. Favorite")
        print("8. Lihat favorite")
        print("9. History")
        print("10. Rating")
        print("11. Rekomendasi")
        print("12. Cari lagu")
        print("13. Sort lagu")
        print("14. Logout")

        c = input("Pilih: ")

        if c == "1":
            clear(); display_songs(); pause()
        elif c == "2":
            play_song_flow(u)
        elif c == "3":
            create_playlist(u)
        elif c == "4":
            add_to_playlist(u)
        elif c == "5":
            clear(); show_all_playlists(u); pause()
        elif c == "6":
            play_playlist(u)
        elif c == "7":
            add_favorite(u)
        elif c == "8":
            clear(); show_favorites(u); pause()
        elif c == "9":
            clear(); show_history(u); pause()
        elif c == "10":
            give_rating(u)
        elif c == "11":
            clear(); show_rekomendasi(); pause()
        elif c == "12":
            search_and_play()
        elif c == "13":
            sort_songs()
        elif c == "14":
            break

def display_songs():
    print("===== DAFTAR LAGU =====")
    for g, m in songs.items():
        print(f"\n--- {g} ---")
        for sid, (t, a, d, w) in m.items():
            if w:
                print(f"{sid}. {t} - {a} ({d} min) | tambah: {w}")
            else:
                print(f"{sid}. {t} - {a} ({d} min)")

def play_progress(dur):
    for i in range(1, dur+1):
        bar = "=" * i
        sys.stdout.write(f"\r[{bar:<20}] {i}/{dur} menit")
        sys.stdout.flush()
        time.sleep(1)
    print()

def play_song_flow(u):
    clear()
    display_songs()
    try:
        sid = int(input("ID: "))
    except:
        print("Invalid."); pause(); return

    s = find_song_by_id(sid)
    if not s:
        print("Tidak ada."); pause(); return

    title, artist, dur, _ = s
    clear()
    print(f"Playing: {title} - {artist}")
    play_progress(dur)

    history.setdefault(u, []).append(sid)
    pause()

def create_playlist(u):
    clear()
    print("=== BUAT PLAYLIST BARU ===")
    
    if u not in user_playlists:
        user_playlists[u] = {}
    
    nama = input("Nama playlist: ").strip()
    
    if nama == "":
        print("Nama tidak boleh kosong.")
        pause()
        return
    
    if nama in user_playlists[u]:
        print("Nama playlist sudah ada.")
        pause()
        return
    
    user_playlists[u][nama] = []
    print(f"Playlist '{nama}' berhasil dibuat.")
    pause()

def add_to_playlist(u):
    clear()
    
    if u not in user_playlists or not user_playlists[u]:
        print("Anda belum memiliki playlist. Buat playlist terlebih dahulu.")
        pause()
        return
    
    print("=== PLAYLIST ANDA ===")
    playlist_names = list(user_playlists[u].keys())
    for i, nama in enumerate(playlist_names, 1):
        print(f"{i}. {nama}")
    
    try:
        idx = int(input("\nPilih playlist (nomor): ")) - 1
        if idx < 0 or idx >= len(playlist_names):
            print("Nomor tidak valid.")
            pause()
            return
    except:
        print("Invalid.")
        pause()
        return
    
    selected_playlist = playlist_names[idx]
    
    while True:
        clear()
        print(f"=== TAMBAH KE PLAYLIST: {selected_playlist} ===")
        display_songs()
        try:
            sid = int(input("\nID: "))
        except:
            print("Invalid.")
            pause()
            continue

        if not find_song_by_id(sid):
            print("Tidak ada.")
            pause()
            continue

        user_playlists[u][selected_playlist].append(sid)
        print("Ditambahkan.")
        
        tambah = input("\nApakah ada yang mau ditambahkan lagi? (y/n): ").lower()
        if tambah != 'y':
            break

def show_all_playlists(u):
    if u not in user_playlists or not user_playlists[u]:
        print("Anda belum memiliki playlist.")
        return
    
    print("=== SEMUA PLAYLIST ANDA ===")
    for nama, songs_list in user_playlists[u].items():
        print(f"\n--- {nama} ---")
        if not songs_list:
            print("  (kosong)")
        else:
            for sid in songs_list:
                s = find_song_by_id(sid)
                if s:
                    print(f"  - {s[0]} - {s[1]}")

def show_playlist(u):
    pl = playlists.get(u, [])
    if not pl:
        print("Playlist kosong."); return
    for sid in pl:
        s = find_song_by_id(sid)
        if s:
            print(f"- {s[0]} - {s[1]}")

def play_playlist(u):
    clear()
    
    if u not in user_playlists or not user_playlists[u]:
        print("Anda belum memiliki playlist.")
        pause()
        return
    
    print("=== PILIH PLAYLIST ===")
    playlist_names = list(user_playlists[u].keys())
    for i, nama in enumerate(playlist_names, 1):
        jumlah = len(user_playlists[u][nama])
        print(f"{i}. {nama} ({jumlah} lagu)")
    
    try:
        idx = int(input("\nPilih playlist (nomor): ")) - 1
        if idx < 0 or idx >= len(playlist_names):
            print("Nomor tidak valid.")
            pause()
            return
    except:
        print("Invalid.")
        pause()
        return
    
    selected_playlist = playlist_names[idx]
    pl = user_playlists[u][selected_playlist]
    
    if not pl:
        print("Playlist kosong.")
        pause()
        return
    
    clear()
    print(f"=== PLAYLIST: {selected_playlist} ===")
    for sid in pl:
        s = find_song_by_id(sid)
        if s:
            print(f"{sid}. {s[0]} - {s[1]} ({s[2]} min)")
    
    print("\nMemutar semua lagu dalam playlist...")
    time.sleep(1)
    
    for sid in pl:
        s = find_song_by_id(sid)
        if s:
            title, artist, dur, _ = s
            clear()
            print(f"Playing: {title} - {artist}")
            play_progress(dur)
            history.setdefault(u, []).append(sid)
            print("\n")
            time.sleep(1)
    
    print("Semua lagu dalam playlist telah diputar.")
    pause()

def add_favorite(u):
    clear()
    display_songs()
    try:
        sid = int(input("ID: "))
    except:
        print("Invalid."); pause(); return

    if not find_song_by_id(sid):
        print("Tidak ada."); pause(); return

    favorites.setdefault(u, set()).add(sid)
    print("Ditambahkan ke favorite."); pause()

def show_favorites(u):
    fav = favorites.get(u, set())
    if not fav:
        print("Kosong."); return
    for sid in fav:
        s = find_song_by_id(sid)
        if s:
            print(f"- {s[0]} - {s[1]}")

def show_history(u):
    h = history.get(u, [])
    if not h:
        print("Kosong."); return
    for sid in h[-10:]:
        s = find_song_by_id(sid)
        if s:
            print(f"- {s[0]} - {s[1]}")

def give_rating(u):
    clear()
    display_songs()
    try:
        sid = int(input("ID: "))
    except:
        print("Invalid."); pause(); return

    if not find_song_by_id(sid):
        print("Tidak ada."); pause(); return

    try:
        rate = int(input("Rating 1-5: "))
    except:
        print("Harus angka."); pause(); return

    if rate < 1 or rate > 5:
        print("1-5!"); pause(); return

    ratings.setdefault(sid, []).append(rate)
    print("Terima kasih."); pause()

def show_rekomendasi():
    print("=== REKOMENDASI ===")
    rec = []
    for sid, v in ratings.items():
        if v:
            avg = sum(v)/len(v)
            if avg >= 4:
                rec.append((sid, avg))

    if not rec:
        print("Belum ada.")
        return

    rec.sort(key=lambda x: x[1], reverse=True)

    for sid, avg in rec:
        s = find_song_by_id(sid)
        if s:
            print(f"- {s[0]} - {s[1]} ({avg:.2f})")

def search_and_play():
    clear()
    q = input("Cari judul/penyanyi: ").lower().strip()
    if not q:
        print("Kosong."); pause(); return

    found = []
    for g, m in songs.items():
        for sid, (t, a, d, w) in m.items():
            if q in t.lower() or q in a.lower():
                found.append((sid, t, a, d, g))

    if not found:
        print("Tidak ditemukan."); pause(); return

    print("=== HASIL ===")
    for sid, t, a, d, g in found:
        print(f"{sid}. {t} - {a} ({d} min) [{g}]")

    try:
        pilih = int(input("\nMasukkan ID untuk play: "))
    except:
        print("Invalid."); pause(); return

    if not find_song_by_id(pilih):
        print("ID tidak valid."); pause(); return

    clear()
    s = find_song_by_id(pilih)
    print(f"Playing: {s[0]} - {s[1]}")
    play_progress(s[2])
    pause()

def sort_songs():
    clear()
    print("1. Judul A-Z")
    print("2. Penyanyi A-Z")
    print("3. Durasi pendek -> panjang")
    p = input("Pilih: ")

    lst = []
    for g, m in songs.items():
        for sid, (t, a, d, w) in m.items():
            lst.append((sid, t, a, d, g))

    if p == "1":
        lst.sort(key=lambda x: x[1].lower())
    elif p == "2":
        lst.sort(key=lambda x: x[2].lower())
    elif p == "3":
        lst.sort(key=lambda x: x[3])
    else:
        print("Invalid."); pause(); return

    for sid, t, a, d, g in lst:
        print(f"{sid}. {t} - {a} ({d} min) [{g}]")

    pause()

def main():
    init_data()

    while True:
        clear()
        print("=== Spotify Versi Lite ===")
        print("1. Register")
        print("2. Login")
        print("3. Keluar")

        c = input("Pilih: ")

        if c == "1":
            register()
        elif c == "2":
            u = login()
            if not u:
                continue
            if roles.get(u) == "admin":
                admin_menu(u)
            else:
                user_menu(u)
        elif c == "3":
            print("Keluar...")
            time.sleep(0.5)
            break
        else:
            print("Invalid."); pause()

if __name__ == "__main__":
    main()