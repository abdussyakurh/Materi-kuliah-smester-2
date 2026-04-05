import random
import time

player = {
    "nama": "Commander",
    "darah": 100,
    "energy": 50,
    "coin": 100,
    "inventory": ["Ransum Militer"]
}

def player_status():
    print(f"\n--- STATUS {player['nama'].upper()} ---")
    print(f"❤️ Darah   : {player['darah']}")
    print(f"⚡ Energy  : {player['energy']}")
    print(f"💰 Coin    : {player['coin']}")
    print(f"🎒 Bag     : {player['inventory']}")
    print("-" * 20)

def serang_musuh(musuh):
    # Cek apakah energy cukup untuk menyerang
    biaya_energy = 15
    
    if player['energy'] >= biaya_energy:
        player['energy'] -= biaya_energy
        damage = random.randint(10, 25)
        musuh['hp'] -= damage
        print(f"💥 Kamu menyerang {musuh['name']}! Damage: {damage}")
        print(f"⚡ Energy berkurang {biaya_energy}. Sisa Energy: {player['energy']}")
    else:
        print("❌ Energy terlalu rendah! Kamu perlu istirahat atau makan.")

def makan():
    if "Ransum Militer" in player['inventory']:
        player['inventory'].remove("Ransum Militer")
        player['energy'] = min(100, player['energy'] + 30) # Maksimal 100
        player['darah'] = min(100, player['darah'] + 10)
        print("🍱 Memakan Ransum Militer... Darah dan Energy bertambah!")
    else:
        print("🚫 Kamu tidak punya makanan di inventory.")

def regenerasi_energy():
    print("⏳ Beristirahat selama 3 detik untuk memulihkan energy...")
    time.sleep(3) # Program berhenti selama 3 detik
    player['energy'] = min(100, player['energy'] + 20)
    print(f"✨ Energy berhasil dipulihkan! Energy sekarang: {player['energy']}")

# --- SIMULASI GAME ---
musuh_saat_ini = {"name": "Orc Sniper", "hp": 100, "attack": 10}

player_status()
serang_musuh(musuh_saat_ini) # Menyerang
makan()                      # Makan dari inventory
regenerasi_energy()          # Tunggu 3 detik
player_status()