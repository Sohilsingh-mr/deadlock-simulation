import tkinter as tk
from tkinter import messagebox

def calculate_need(maxm, allot):
    return [[maxm[i][j] - allot[i][j] for j in range(len(maxm[0]))] for i in range(len(maxm))]

def is_safe(processes, avail, maxm, allot):
    n = len(processes)
    m = len(avail)

    need = calculate_need(maxm, allot)
    finish = [False] * n
    safe_seq = []
    work = avail.copy()

    while len(safe_seq) < n:
        found = False
        for i in range(n):
            if not finish[i] and all(need[i][j] <= work[j] for j in range(m)):
                for j in range(m):
                    work[j] += allot[i][j]
                safe_seq.append(processes[i])
                finish[i] = True
                found = True
        if not found:
            return False, []

    return True, safe_seq

def generate_fields():
    for widget in frame_inputs.winfo_children():
        widget.destroy()

    try:
        n = int(entry_p.get())
        m = int(entry_r.get())
    except:
        messagebox.showerror("Error", "Enter valid numbers")
        return

    global alloc_entries, max_entries, avail_entries
    alloc_entries, max_entries = [], []

    tk.Label(frame_inputs, text="Allocation", fg="white", bg="#1e1e1e").grid(row=0, column=0, columnspan=m)
    tk.Label(frame_inputs, text="Max", fg="white", bg="#1e1e1e").grid(row=0, column=m+1, columnspan=m)

    for i in range(n):
        row = []
        for j in range(m):
            e = tk.Entry(frame_inputs, width=4, justify="center", bg="#2d2d2d", fg="white")
            e.grid(row=i+1, column=j, padx=4, pady=4)
            row.append(e)
        alloc_entries.append(row)

    for i in range(n):
        row = []
        for j in range(m):
            e = tk.Entry(frame_inputs, width=4, justify="center", bg="#2d2d2d", fg="white")
            e.grid(row=i+1, column=j+m+1, padx=4, pady=4)
            row.append(e)
        max_entries.append(row)

    tk.Label(frame_inputs, text="Available", fg="white", bg="#1e1e1e").grid(row=n+2, column=0)
    avail_entries = []
    for j in range(m):
        e = tk.Entry(frame_inputs, width=4, justify="center", bg="#2d2d2d", fg="white")
        e.grid(row=n+3, column=j, padx=4, pady=4)
        avail_entries.append(e)

def check_safe():
    try:
        n = int(entry_p.get())
        m = int(entry_r.get())
        processes = [f"P{i}" for i in range(n)]

        allot = [[int(alloc_entries[i][j].get()) for j in range(m)] for i in range(n)]
        maxm = [[int(max_entries[i][j].get()) for j in range(m)] for i in range(n)]
        avail = [int(avail_entries[j].get()) for j in range(m)]
    except:
        messagebox.showerror("Error", "Fill all fields")
        return

    safe, seq = is_safe(processes, avail, maxm, allot)

    if safe:
        result_label.config(text="SAFE: " + " → ".join(seq), fg="#00ff9c")
    else:
        result_label.config(text="DEADLOCK DETECTED", fg="red")

root = tk.Tk()
root.title("Deadlock Simulator")
root.geometry("650x500")
root.configure(bg="#1e1e1e")

main = tk.Frame(root, bg="#1e1e1e")
main.pack(pady=20)

tk.Label(main, text="Deadlock Simulator", font=("Arial", 16, "bold"),
         fg="white", bg="#1e1e1e").grid(row=0, column=0, columnspan=2, pady=10)

tk.Label(main, text="Processes:", fg="white", bg="#1e1e1e").grid(row=1, column=0)
entry_p = tk.Entry(main, width=10)
entry_p.grid(row=1, column=1)

tk.Label(main, text="Resources:", fg="white", bg="#1e1e1e").grid(row=2, column=0)
entry_r = tk.Entry(main, width=10)
entry_r.grid(row=2, column=1)

tk.Button(main, text="Generate", command=generate_fields,
          bg="#3a86ff", fg="white", width=15).grid(row=3, column=0, columnspan=2, pady=10)

frame_inputs = tk.Frame(main, bg="#1e1e1e")
frame_inputs.grid(row=4, column=0, columnspan=2)

tk.Button(main, text="Check Safe State", command=check_safe,
          bg="#00b894", fg="white", width=20).grid(row=5, column=0, columnspan=2, pady=15)

result_label = tk.Label(main, text="", font=("Arial", 12, "bold"),
                        bg="#1e1e1e")
result_label.grid(row=6, column=0, columnspan=2)

root.mainloop()
