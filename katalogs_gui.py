# Filmu un spēļu katalogs v0.1 (B variants - Tkinter)
import tkinter as tk
from tkinter import messagebox
import random 

katalogs = [
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox", "vertejums": 8, "statuss": "Pabeigts"}
]
pasreizejie_dati = []

def atjaunot_sarakstu(paradit_sarakstu=None):
    global pasreizejie_dati
    saraksta_logs.delete(0, tk.END)
    if paradit_sarakstu is None:
        pasreizejie_dati = katalogs
    else:
        pasreizejie_dati = paradit_sarakstu

    for i, ieraksts in enumerate(pasreizejie_dati):
        teksts = f"{i + 1}. {ieraksts['nosaukums']} ({ieraksts['tips']}) - {ieraksts['vertejums']}/10 - {ieraksts['statuss']} - {ieraksts['zanrs']}"
        saraksta_logs.insert(tk.END, teksts)

def pievienot_ierakstu():
    n = ievade_nosaukums.get().strip()
    t = tip_var.get()
    z = zanrs_var.get()
    s = status_var.get()
    v_teksts = ievade_vertejums.get().strip()

    if not n or not t or not z or not v_teksts or not s:
            messagebox.showerror("Kļūda", "Lūdzu, aizpildiet visus laukus.")
            return
    try:
        v = int(v_teksts)
    except ValueError:
        messagebox.showerror("Kļūda", "Vērtējumam jābūt veselam skaitlim.")
        return
    
    if not (0 <= v <= 10):
        messagebox.showerror("Kļūda", "Vērtējums jābūt skaitlim no 0 līdz 10.")
        return
    

    katalogs.append({
        "nosaukums": n,
        "tips": t,
        "zanrs": z,
        "vertejums": v,
        "statuss": s
    })

    messagebox.showinfo("Veiksmīgi", f"Ieraksts '{n}' pievienots katalogam.")

    ievade_nosaukums.delete(0, tk.END)
    tip_var.set("")
    zanrs_var.set("")
    ievade_vertejums.delete(0, tk.END)
    status_var.set("")
    ievade_mekletajs.delete(0, tk.END)
    atjaunot_sarakstu()


def ieteikt_sovakar(tips):
    planotie = []
    for ieraksts in katalogs:
        if ieraksts["statuss"] == "Plānots" and ieraksts["tips"] == tips:
            planotie.append(ieraksts)
    if len(planotie) == 0:
        messagebox.showinfo("Ieteikums", f"Nav nevienas plānotā ieraksta kategorijā '{tips}'.")
        return

    ieteikts = random.choice(planotie)
    messagebox.showinfo("Ieteikums", f"Šodien ieteicams: {ieteikts['nosaukums']} ({ieteikts['zanrs']})")

def meklet_ierakstus(event=None):
    meklejums = ievade_mekletajs.get().strip().lower()
    
    if not meklejums:
        atjaunot_sarakstu()
        return
    
    atrasti = []
    for ieraksts in katalogs:
        if meklejums in ieraksts['nosaukums'].lower() or meklejums in ieraksts["zanrs"].lower():
            atrasti.append(ieraksts)
    atjaunot_sarakstu(atrasti)

    if len(atrasti) == 0:
        saraksta_logs.insert(tk.END, "Nav atrasts neviens ieraksts ar šo meklējumu.")

def dzest_ierakstu():
    if len(pasreizejie_dati) == 0:
        messagebox.showerror("Kļūda", "Nav ierakstu, ko dzēst.")
        return
    izveletais = saraksta_logs.curselection()

    if not izveletais:
        messagebox.showerror("Kļūda", "Lūdzu, izvēlieties ierakstu, ko dzēst.")
        return
    
    indeks = izveletais[0]
    izveletais_ieraksts = pasreizejie_dati[indeks]
    dzestais_ieraksts = izveletais_ieraksts["nosaukums"]

    katalogs.remove(izveletais_ieraksts)
    atjaunot_sarakstu()
    messagebox.showinfo("Veiksmīgi", f"Ieraksts '{dzestais_ieraksts}' ir dzēsts no katalogs.")


# Krāsas un foni
BG_GALVENAIS = "#1e1e2e"    # Tumšs fons
BG_RAMIS = "#28283d"        # Nedaudz gaišāks rāmju fons
BG_IEVADE = "#363652"       # Ievades lauku fons
FG_TEKSTS = "#cdd6f4"       # Gaišs teksts
FG_VIRSRAKSTS = "#89b4fa"   # Gaiši zils akcents
BTN_ZALS = "#a6e3a1"        # Zaļa poga (Pievienot)
BTN_ZILS = "#89b4fa"        # Zila poga (Ieteikt)
BTN_SARKANS = "#f38ba8"     # Sarkana poga (Dzēst)
BTN_NEITRALS = "#45475a"    # Neitrāla poga (Notīrīt)
BTN_TEKSTS = "#11111b"      # Tumšs teksts uz spilgtām pogām

FONTS_VIRSRAKSTS = ("Segoe UI", 16, "bold")
FONTS_RAMIS = ("Segoe UI", 10, "bold")
FONTS_TEKSTS = ("Segoe UI", 10)
FONTS_SARAKSTS = ("Segoe UI", 10)


logs = tk.Tk()
logs.title("Filmu un spēļu katalogs v1.0")
logs.geometry("580x700")
logs.configure(bg=BG_GALVENAIS)
logs.resizable(False, False)

tk.Label(logs, text="Filmu un spēļu katalogs",
          font=FONTS_VIRSRAKSTS, bg=BG_GALVENAIS, fg=FG_VIRSRAKSTS
         ).pack(pady=(15, 10))

tk.Label(logs, text="Nosaukums:").grid(row=2, column=0, sticky="w", padx=10)
ievade_nosaukums = tk.Entry(logs)
ievade_nosaukums.grid(row=2, column=1, padx=10)

tk.Label(logs, text="Tips (Filma/Spēle):").grid(row=3, column=0, sticky="w", padx=10)
tip_var = tk.StringVar()
ievade_tips = tk.OptionMenu(logs, tip_var, "Filma", "Spēle")
ievade_tips.grid(row=3, column=1, padx=10)

tk.Label(logs, text="Žanrs:").grid(row=4, column=0, sticky="w", padx=10)
zanrs_var = tk.StringVar()
ievade_zanrs = tk.OptionMenu(logs, zanrs_var, "Sci-Fi", "RPG", "Sandbox", "Draudzības", "Komēdija", "Dramatiska")
ievade_zanrs.grid(row=4, column=1, padx=10)

tk.Label(logs, text="Vērtējums (0-10):").grid(row=5, column=0, sticky="w", padx=10)
ievade_vertejums = tk.Entry(logs)
ievade_vertejums.grid(row=5, column=1, padx=10)

tk.Label(logs, text="Statuss (Pabeigts/Plānots):").grid(row=6, column=0, sticky="w", padx=10)
status_var = tk.StringVar()
ievade_statuss = tk.OptionMenu(logs, status_var, "Pabeigts", "Plānots")
ievade_statuss.grid(row=6, column=1, padx=10)

tk.Button(logs, text="Pievienot", command=pievienot_ierakstu).grid(row=7, column=0, columnspan=2, pady=10)
tk.Button(logs, text="Ko spēlēt šovakar?", command=lambda: ieteikt_sovakar("Spēle")).grid(row=8, column=0, padx=10, pady=5)
tk.Button(logs, text="Ko skatīties šovakar?", command=lambda: ieteikt_sovakar("Filma")).grid(row=8, column=1, padx=10, pady=5)

tk.Button(logs, text="Dzēst ierakstu", command=dzest_ierakstu).grid(row=12, column=0, columnspan=2, pady=10)

tk.Label(logs, text="Meklēt (raksti uzreiz):").grid(row=11, column=0, sticky="w", padx=10)
ievade_mekletajs = tk.Entry(logs)
ievade_mekletajs.grid(row=11, column=1, padx=10, pady=5)
ievade_mekletajs.bind("<KeyRelease>", meklet_ierakstus)

atjaunot_sarakstu()
logs.mainloop()
#smeg
