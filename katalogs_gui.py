# Filmu un spēļu katalogs v0.1 (B variants - Tkinter)
import tkinter as tk
from tkinter import messagebox

katalogs = [
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox", "vertejums": 8, "statuss": "Pabeigts"}
]

def atjaunot_sarakstu():
    saraksta_logs.delete(0, tk.END)
    for i, ieraksts in enumerate(katalogs):
        teksts = f"{i + 1}. {ieraksts['nosaukums']} ({ieraksts['tips']}) - {ieraksts['vertejums']}/10 - {ieraksts['statuss']} - {ieraksts['zanrs']}"
        saraksta_logs.insert(tk.END, teksts)

def pievienot_ierakstu():
    n = ievade_nosaukums.get()
    t = ievade_tips.cget("text")
    z = ievade_zanrs.get()
    try:
        v = int(ievade_vertejums.get().strip())
    except ValueError:
        messagebox.showerror("Kļūda", "Vērtējumam jābūt veselam skaitlim.")
        return
    s = ievade_statuss.cget("text")
    
    if not n or not t or not z or v is None or not s:
        messagebox.showerror("Kļūda", "Lūdzu, aizpildiet visus laukus.")
        return
    elif v < 0 or v > 10:
        messagebox.showerror("Kļūda", "Vērtējums jābūt skaitlim no 0 līdz 10.")
        return
    
    else:
        messagebox.showinfo("Veiksmīgi", f"Ieraksts '{n}' pievienots katalogam.")

    katalogs.append({
        "nosaukums": n,
        "tips": t,
        "zanrs": z,
        "vertejums": v,
        "statuss": s
    })

    ievade_nosaukums.delete(0, tk.END)
    ievade_tips.setvar("text", "")
    ievade_zanrs.delete(0, tk.END)
    ievade_vertejums.delete(0, tk.END)
    ievade_statuss.setvar("text", "")
    atjaunot_sarakstu()

logs = tk.Tk()
logs.title("Filmu un spēļu katalogs v0.1")
logs.geometry("450x500")

tk.Label(logs, text="Mans katalogs").grid(row=0, column=0, columnspan=2, pady=10)

saraksta_logs = tk.Listbox(logs, width=55, height=10)
saraksta_logs.grid(row=1, column=0, columnspan=2, padx=10)

tk.Label(logs, text="Nosaukums:").grid(row=2, column=0, sticky="w", padx=10)
ievade_nosaukums = tk.Entry(logs)
ievade_nosaukums.grid(row=2, column=1, padx=10)

tk.Label(logs, text="Tips (Filma/Spēle):").grid(row=3, column=0, sticky="w", padx=10)
ievade_tips = tk.OptionMenu(logs, tk.StringVar(value="Filma"), "Filma", "Spēle")
ievade_tips.grid(row=3, column=1, padx=10)

tk.Label(logs, text="Žanrs:").grid(row=4, column=0, sticky="w", padx=10)
ievade_zanrs = tk.Entry(logs)
ievade_zanrs.grid(row=4, column=1, padx=10)

tk.Label(logs, text="Vērtējums (0-10):").grid(row=5, column=0, sticky="w", padx=10)
ievade_vertejums = tk.Entry(logs)
ievade_vertejums.grid(row=5, column=1, padx=10)

tk.Label(logs, text="Statuss (Pabeigts/Plānots):").grid(row=6, column=0, sticky="w", padx=10)
ievade_statuss = tk.OptionMenu(logs, tk.StringVar(value="Pabeigts"), "Pabeigts", "Plānots")
ievade_statuss.grid(row=6, column=1, padx=10)

tk.Button(logs, text="Pievienot", command=pievienot_ierakstu).grid(row=7, column=0, columnspan=2, pady=10)

atjaunot_sarakstu()
logs.mainloop()
