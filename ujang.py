import random

def predikat(nilai):
    if nilai >= 90:
        return "A"
    elif nilai >= 80:
        return "B"
    elif nilai >= 70:
        return "C"
    elif nilai >= 60:
        return "D"
    else: 
        return "E"

siswa = ["Andi", "Budi", "Cici", "Dewi", "Eka"]

for nama in siswa:
    nilai = random.randint(80,100)
    grade = predikat(nilai)
    print(f"{nama}: {nilai} ({grade})")
