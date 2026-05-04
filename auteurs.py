
import customtkinter as ctk
from tkinter import ttk, messagebox, filedialog
import database as db

id_selectionne = None
tri_ordre = {}

def on_select(event):
    global id_selectionne
    sel = tree.selection()
    if not sel:
        return
    valeurs = tree.item(sel[0])["values"]
    id_selectionne = valeurs[0]
    e_nom.delete(0, "end");    e_nom.insert(0, valeurs[1])
    e_prenom.delete(0, "end"); e_prenom.insert(0, valeurs[2])
    e_nat.delete(0, "end");    e_nat.insert(0, valeurs[3])

def charger():
    tree.delete(*tree.get_children())
    for ligne in db.get_auteurs():
        tree.insert("", "end", values=ligne)
    maj_stats()

def rechercher(*args):
    terme = var_search.get().strip()
    tree.delete(*tree.get_children())
    lignes = db.chercher_auteurs(terme) if terme else db.get_auteurs()
    for ligne in lignes:
        tree.insert("", "end", values=ligne)

def trier_colonne(col):
    lignes = [(tree.set(k, col), k) for k in tree.get_children("")]
    inverse = tri_ordre.get(col, False)
    lignes.sort(reverse=inverse)
    for i, (_, k) in enumerate(lignes):
    	tree.move(k, "", i)
    tri_ordre[col] = not inverse
    for c in ("ID", "Nom", "Prenom", "Nationalite"):
        arrow = " ▲" if (c == col and not inverse) else (" ▼" if c == col else "")
        tree.heading(c, text=c + arrow)

def ajouter():
    nom = e_nom.get().strip()
    if not nom:
        messagebox.showerror("Erreur de validation", "Le champ Nom est obligatoire.")
        return
    try:
        db.ajouter_auteur(nom, e_prenom.get().strip(), e_nat.get().strip())
        charger()
        vider_formulaire()
        messagebox.showinfo("Succes", "Auteur ajoute avec succes !")
    except Exception as e:
        messagebox.showerror("Erreur base de donnees", str(e))

def modifier():
    if not id_selectionne:
        messagebox.showwarning("Attention", "Selectionnez un auteur a modifier.")
        return
    nom = e_nom.get().strip()
    if not nom:
        messagebox.showerror("Erreur de validation", "Le champ Nom est obligatoire.")
        return
    try:
        db.modifier_auteur(id_selectionne, nom, e_prenom.get().strip(), e_nat.get().strip())
        charger()
        vider_formulaire()
        messagebox.showinfo("Succes", "Auteur modifie avec succes !")
    except Exception as e:
        messagebox.showerror("Erreur", str(e))

def supprimer():
    if not id_selectionne:
        messagebox.showwarning("Attention", "Selectionnez un auteur a supprimer.")
        return
    if messagebox.askyesno("Confirmation de suppression", "Voulez-vous vraiment supprimer cet auteur ?"):
        try:
            db.supprimer_auteur(id_selectionne)
            charger()
            vider_formulaire()
        except Exception as e:
            messagebox.showerror("Erreur", str(e))

def exporter_csv():
    fichier = filedialog.asksaveasfilename(
        defaultextension=".csv",
        filetypes=[("Fichier CSV", "*.csv")],
        title="Enregistrer l'export CSV"
    )
    if not fichier:
        return
    lignes = [tree.item(k)["values"] for k in tree.get_children()]
    db.export_csv(fichier, ["ID", "Nom", "Prenom", "Nationalite"], lignes)
    messagebox.showinfo("Export CSV", f"Donnees exportees dans :\n{fichier}")

def vider_formulaire():
    global id_selectionne
    id_selectionne = None
    e_nom.delete(0, "end")
    e_prenom.delete(0, "end")
    e_nat.delete(0, "end")
    for s in tree.selection():
        tree.selection_remove(s)

def maj_stats():
    nb = len(tree.get_children())
    lbl_stats.configure(text=f"Total auteurs : {nb}")

def charger_onglet(parent):
    global tree, e_nom, e_prenom, e_nat, var_search, lbl_stats

    top = ctk.CTkFrame(parent, fg_color="transparent")
    top.pack(fill="x", padx=8, pady=(10, 4))

    ctk.CTkLabel(top, text="Gestion des Auteurs",
                 font=ctk.CTkFont("Georgia", 16, weight="bold"),
                 text_color="#4A1040").pack(side="left")

    ctk.CTkButton(top, text="⬇ Exporter CSV", width=130, height=30,
                  font=ctk.CTkFont(size=12),
                  fg_color="#1565C0", hover_color="#0D47A1",
                  corner_radius=8, command=exporter_csv).pack(side="right", padx=4)

    barre = ctk.CTkFrame(parent, fg_color="transparent")
    barre.pack(fill="x", padx=8, pady=(0, 6))

    ctk.CTkLabel(barre, text="Rechercher :", font=ctk.CTkFont(size=12)).pack(side="left", padx=(0,6))
    var_search = ctk.StringVar()
    var_search.trace_add("write", rechercher)
    ctk.CTkEntry(barre, textvariable=var_search, width=260, height=32,
                 corner_radius=6, border_color="#9B7BA0",
                 font=ctk.CTkFont(size=12)).pack(side="left")
    ctk.CTkButton(barre, text="Effacer", width=70, height=32,
                  fg_color="#9B7BA0", hover_color="#7B5A80",
                  corner_radius=6, font=ctk.CTkFont(size=12),
                  command=lambda: var_search.set("")).pack(side="left", padx=6)

    lbl_stats = ctk.CTkLabel(barre, text="Total auteurs : 0",
                              font=ctk.CTkFont(size=11),
                              text_color="#6A1040")
    lbl_stats.pack(side="right", padx=8)

    frame_table = ctk.CTkFrame(parent, fg_color="transparent")
    frame_table.pack(fill="both", expand=True, padx=8, pady=(0, 6))

    style = ttk.Style()
    style.theme_use("clam")
    style.configure("Treeview",
                    background="#FDF0F5",
                    foreground="#3B1A2E",
                    rowheight=26,
                    fieldbackground="#FDF0F5",
                    bordercolor="#C48FB0",
                    borderwidth=1,
                    font=("Georgia", 11))
    style.configure("Treeview.Heading",
                    background="#7B2D4E",
                    foreground="white",
                    font=("Georgia", 11, "bold"),
                    relief="flat")
    style.map("Treeview",
              background=[("selected", "#C2185B")],
              foreground=[("selected", "white")])
    style.map("Treeview.Heading", background=[("active", "#9B1A3E")])

    colonnes = ("ID", "Nom", "Prenom", "Nationalite")
    tree = ttk.Treeview(frame_table, columns=colonnes, show="headings",
                        height=12, style="Treeview")

    tree.heading("ID",          text="ID",          command=lambda: trier_colonne("ID"))
    tree.heading("Nom",         text="Nom",         command=lambda: trier_colonne("Nom"))
    tree.heading("Prenom",      text="Prenom",      command=lambda: trier_colonne("Prenom"))
    tree.heading("Nationalite", text="Nationalite", command=lambda: trier_colonne("Nationalite"))

    tree.column("ID",          width=50,  anchor="center")
    tree.column("Nom",         width=200)
    tree.column("Prenom",      width=200)
    tree.column("Nationalite", width=200)

    tree.tag_configure("pair",   background="#FDF0F5")
    tree.tag_configure("impair", background="#F3D6E4")

    scroll_v = ttk.Scrollbar(frame_table, orient="vertical",   command=tree.yview)
    scroll_h = ttk.Scrollbar(frame_table, orient="horizontal", command=tree.xview)
    tree.configure(yscrollcommand=scroll_v.set, xscrollcommand=scroll_h.set)

    tree.grid(row=0, column=0, sticky="nsew")
    scroll_v.grid(row=0, column=1, sticky="ns")
    scroll_h.grid(row=1, column=0, sticky="ew")
    frame_table.grid_rowconfigure(0, weight=1)
    frame_table.grid_columnconfigure(0, weight=1)

    tree.bind("<<TreeviewSelect>>", on_select)

    frame_form = ctk.CTkFrame(parent, fg_color="#F3D6E4", corner_radius=10)
    frame_form.pack(fill="x", padx=8, pady=(0, 6))

    ligne = ctk.CTkFrame(frame_form, fg_color="transparent")
    ligne.pack(fill="x", padx=10, pady=8)

    ctk.CTkLabel(ligne, text="Nom *", font=ctk.CTkFont(size=12), width=70).pack(side="left")
    e_nom = ctk.CTkEntry(ligne, width=180, font=ctk.CTkFont(size=12),
                          border_color="#9B7BA0", corner_radius=6)
    e_nom.pack(side="left", padx=(0, 14))

    ctk.CTkLabel(ligne, text="Prenom", font=ctk.CTkFont(size=12), width=70).pack(side="left")
    e_prenom = ctk.CTkEntry(ligne, width=180, font=ctk.CTkFont(size=12),
                             border_color="#9B7BA0", corner_radius=6)
    e_prenom.pack(side="left", padx=(0, 14))

    ctk.CTkLabel(ligne, text="Nationalite", font=ctk.CTkFont(size=12), width=90).pack(side="left")
    e_nat = ctk.CTkEntry(ligne, width=180, font=ctk.CTkFont(size=12),
                          border_color="#9B7BA0", corner_radius=6)
    e_nat.pack(side="left")

    frame_btns = ctk.CTkFrame(parent, fg_color="transparent")
    frame_btns.pack(fill="x", padx=8, pady=(0, 6))

    ctk.CTkButton(frame_btns, text="Ajouter",   width=110, height=34,
                  font=ctk.CTkFont(size=12, weight="bold"),
                  fg_color="#27AE60", hover_color="#1E8449",
                  corner_radius=8, command=ajouter).pack(side="left", padx=4)
    ctk.CTkButton(frame_btns, text="Modifier",  width=110, height=34,
                  font=ctk.CTkFont(size=12, weight="bold"),
                  fg_color="#2980B9", hover_color="#1A5276",
                  corner_radius=8, command=modifier).pack(side="left", padx=4)
    ctk.CTkButton(frame_btns, text="Supprimer", width=110, height=34,
                  font=ctk.CTkFont(size=12, weight="bold"),
                  fg_color="#E74C3C", hover_color="#922B21",
                  corner_radius=8, command=supprimer).pack(side="left", padx=4)

    charger()