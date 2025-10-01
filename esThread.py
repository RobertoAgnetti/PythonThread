import threading
import time

def elabora_immagine(nome_immagine, durata):
    print(f"[+] Inizio elaborazione di {nome_immagine}...")
    time.sleep(durata)
    print(f"[✓] {nome_immagine} elaborata con successo!")

# --- Esecuzione sequenziale ---
inizio = time.time()

elabora_immagine("foto1.png", 3)
elabora_immagine("foto2.png", 3)

fine = time.time()
print(f"\nTempo totale senza threading: {fine - inizio:.2f} secondi\n")

# --- Esecuzione con thread ---
inizio_thread = time.time()

t1 = threading.Thread(target=elabora_immagine, args=("foto1.png", 3))
t2 = threading.Thread(target=elabora_immagine, args=("foto2.png", 3))

t1.start()
t2.start()

t1.join()
t2.join()

fine_thread = time.time()
print(f"\nTempo totale con threading: {fine_thread - inizio_thread:.2f} secondi")
