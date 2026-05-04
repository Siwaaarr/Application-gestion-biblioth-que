
import customtkinter as ctk
from tkinter import ttk, messagebox, filedialog
import database as db

id_selectionne = None
auteurs_map = {}
tri_ordre = {}

def on_select(event):
    global id_selectionne
    sel = tree.selection()
    if not sel:
        return
    v = tree.item(sel[0])["values"]
    id_selectionne = v[0]
    e_titre.delete(0, "end");  e_titre.insert(0, v[1])
    var_auteur.set(v[2])
    e_annee.delete(0, "end");  e_annee.insert(0, v[3] if v[3] else "")
    e_isbn.delete(0, "end");   e_isbn.insert(0, v[4] if v[4] else "")
    e_qte.delete(0, "end");    e_qte.insert(0, v[5])

def charger():
    global auteurs_map
    tree.delete(*tree.get_children())
    for i, ligne in enumerate(db.get_livres()):
        tag = "pair" if i % 2 == 0 else "impair"
        tree.insert("", "end", values=ligne, tags=(tag,))
    liste = db.get_liste_auteurs()
    auteurs_map = {nom: aid for aid, nom in liste}
    cb_auteur.configure(values=list(auteurs_map.keys()))
    maj_stats()

def rechercher(*args):
    terme = var_search.get().strip()
    tree.delete(*tree.get_children())
    lignes = db.chercher_livres(terme) if terme else db.get_livres()
    for i, ligne in enumerate(lignes):
        tag = "pair" if i % 2 == 0 else "impair"
        tree.insert("", "end", values=ligne, tags=(tag,))

def trier_colonne(col):
    lignes = [(tree.set(k, col), k) for k in tree.get_children("")]
    inverse = tri_ordre.get(col, False)
    lignes.sort(reverse=inverse)
    for i, (_, k) in enumerate(lignes):
        tree.move(k, "", i)
    tri_ordre[col] = not inverse
    cols = ("ID", "Titre", "Auteur", "Annee", "ISBN", "Qte")
    for c in cols:
        arrow = " ▲" if (c == col and not inverse) else (" ▼" if c == col else "")
        tree.heading(c, text=c + arrow)

def ajouter():
    titre = e_titre.get().strip()
    if not titre:
        messagebox.showerror("Erreur de validation", "Le titre est obligatoire."); return
    auteur_id = auteurs_map.get(var_auteur.get())
    if not auteur_id:
        messagebox.showerror("Erreur de validation", "Selectionnez un auteur."); return
    try:
        annee = int(e_annee.get()) if e_annee.get().strip() else None
        qte   = int(e_qte.get())   if e_qte.get().strip()   else 1
        isbn  = e_isbn.get().strip() or None
        db.ajouter_livre(titre, auteur_id, annee, isbn, qte)
        charger(); vider_formulaire()
        messagebox.showinfo("Succes", "Livre ajoute avec succes !")
    except ValueError:
        messagebox.showerror("Erreur de validation", "L'annee et la quantite doivent etre des nombres.")
    except Exception as e:
        messagebox.showerror("Erreur base de donnees", str(e))

def modifier():
    if not id_selectionne:
        messagebox.showwarning("Attention", "Selectionnez un livre a modifier."); return
    titre = e_titre.get().strip()
    if not titre:
        messagebox.showerror("Erreur de validation", "Le titre est obligatoire."); return
    auteur_id = auteurs_map.get(var_auteur.get())
    try:
        annee = int(e_annee.get()) if e_annee.get().strip() else None
        qte   = int(e_qte.get())   if e_qte.get().strip()   else 1
        isbn  = e_isbn.get().strip() or None
        db.modifier_livre(id_selectionne, titre, auteur_id, annee, isbn, qte)
        charger(); vider_formulaire()
        messagebox.showinfo("Succes", "Livre modifie avec succes !")
    except ValueError:
        messagebox.showerror("Erreur de validation", "L'annee et la quantite doivent etre des nombres.")
    except Exception as e:
        messagebox.showerror("Erreur", str(e))

def supprimer():
    if not id_selectionne:
        messagebox.showwarning("Attention", "Selectionnez un livre a supprimer."); return
    if messagebox.askyesno("Confirmation de suppression", "Voulez-vous vraiment supprimer ce livre ?"):
        try:
            db.supprimer_livre(id_selectionne); charger(); vider_formulaire()
        except Exception as e:
            messagebox.showerror("Erreur", str(e))

def exporter_csv():
    fichier = filedialog.asksaveasfilename(defaultextension=".csv",
        filetypes=[("Fichier CSV", "*.csv")], title="Exporter les livres")
    if not fichier: return
    lignes = [tree.item(k)["values"] for k in tree.get_children()]
    db.export_csv(fichier, ["ID","Titre","Auteur","Annee","ISBN","Quantite"], lignes)
    messagebox.showinfo("Export CSV", f"Exporte dans :\n{fichier}")

def vider_formulaire():
    global id_selectionne
    id_selectionne = None
    e_titre.delete(0, "end"); e_annee.delete(0, "end")
    e_isbn.delete(0, "end");  e_qte.delete(0, "end"); e_qte.insert(0, "1")
    for s in tree.selection(): tree.selection_remove(s)

def maj_stats():
    lignes = [tree.item(k)["values"] for k in tree.get_children()]
    nb = len(lignes)
    try:
        total_qte = sum(int(l[5]) for l in lignes if l[5])
    except Exception:
        total_qte = 0
    lbl_stats.configure(text=f"Total : {nb} livres  |  Exemplaires : {total_qte}")

def charger_onglet(parent):
    global tree, e_titre, e_annee, e_isbn, e_qte, var_auteur, cb_auteur, var_search, lbl_stats

    top = ctk.CTkFrame(parent, fg_color="transparent")
    top.pack(fill="x", padx=8, pady=(10, 4))
    ctk.CTkLabel(top, text="Gestion des Livres",
                 font=ctk.CTkFont("Georgia", 16, weight="bold"),
                 text_color="#4A1040").pack(side="left")
    ctk.CTkButton(top, text="⬇ Exporter CSV", width=130, height=30,
                  font=ctk.CTkFont(size=12), fg_color="#1565C0", hover_color="#0D47A1",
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
                  fg_color="#9B7BA0", hover_color="#7B5A80", corner_radius=6,
                  font=ctk.CTkFont(size=12),
                  command=lambda: var_search.set("")).pack(side="left", padx=6)
    lbl_stats = ctk.CTkLabel(barre, text="", font=ctk.CTkFont(size=11), text_color="#6A1040")
    lbl_stats.pack(side="right", padx=8)

    frame_table = ctk.CTkFrame(parent, fg_color="transparent")
    frame_table.pack(fill="both", expand=True, padx=8, pady=(0, 6))
    style = ttk.Style()
    style.configure("Treeview", background="#FDF0F5", foreground="#3B1A2E",
                    rowheight=26, fieldbackground="#FDF0F5",
                    bordercolor="#C48FB0", borderwidth=1, font=("Georgia", 11))
    style.configure("Treeview.Heading", background="#7B2D4E", foreground="white",
                    font=("Georgia", 11, "bold"), relief="flat")
    style.map("Treeview", background=[("selected", "#C2185B")], foreground=[("selected", "white")])

    colonnes = ("ID", "Titre", "Auteur", "Annee", "ISBN", "Qte")
    tree = ttk.Treeview(frame_table, columns=colonnes, show="headings", height=11)
    tree.heading("ID",     text="ID",     command=lambda: trier_colonne("ID"))
    tree.heading("Titre",  text="Titre",  command=lambda: trier_colonne("Titre"))
    tree.heading("Auteur", text="Auteur", command=lambda: trier_colonne("Auteur"))
    tree.heading("Annee",  text="Annee",  command=lambda: trier_colonne("Annee"))
    tree.heading("ISBN",   text="ISBN",   command=lambda: trier_colonne("ISBN"))
    tree.heading("Qte",    text="Qte",    command=lambda: trier_colonne("Qte"))
    tree.column("ID",    width=45, anchor="center")
    tree.column("Titre", width=220)
    tree.column("Auteur",width=160)
    tree.column("Annee", width=65, anchor="center")
    tree.column("ISBN",  width=130)
    tree.column("Qte",   width=50, anchor="center")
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

    l1 = ctk.CTkFrame(frame_form, fg_color="transparent")
    l1.pack(fill="x", padx=10, pady=(8, 4))
    ctk.CTkLabel(l1, text="Titre *", font=ctk.CTkFont(size=12), width=60).pack(side="left")
    e_titre = ctk.CTkEntry(l1, width=220, font=ctk.CTkFont(size=12),
                            border_color="#9B7BA0", corner_radius=6)
    e_titre.pack(side="left", padx=(0,14))
    ctk.CTkLabel(l1, text="Auteur *", font=ctk.CTkFont(size=12), width=65).pack(side="left")
    var_auteur = ctk.StringVar()
    cb_auteur = ctk.CTkComboBox(l1, variable=var_auteur, width=200,
                                 font=ctk.CTkFont(size=12), border_color="#9B7BA0")
    cb_auteur.pack(side="left")

    l2 = ctk.CTkFrame(frame_form, fg_color="transparent")
    l2.pack(fill="x", padx=10, pady=(0, 8))
    ctk.CTkLabel(l2, text="Annee", font=ctk.CTkFont(size=12), width=60).pack(side="left")
    e_annee = ctk.CTkEntry(l2, width=80, font=ctk.CTkFont(size=12),
                            border_color="#9B7BA0", corner_radius=6)
    e_annee.pack(side="left", padx=(0,14))
    ctk.CTkLabel(l2, text="ISBN", font=ctk.CTkFont(size=12), width=50).pack(side="left")
    e_isbn = ctk.CTkEntry(l2, width=140, font=ctk.CTkFont(size=12),
                           border_color="#9B7BA0", corner_radius=6)
    e_isbn.pack(side="left", padx=(0,14))
    ctk.CTkLabel(l2, text="Quantite", font=ctk.CTkFont(size=12), width=70).pack(side="left")
    e_qte = ctk.CTkEntry(l2, width=60, font=ctk.CTkFont(size=12),
                          border_color="#9B7BA0", corner_radius=6)
    e_qte.insert(0, "1")
    e_qte.pack(side="left")

    frame_btns = ctk.CTkFrame(parent, fg_color="transparent")
    frame_btns.pack(fill="x", padx=8, pady=(0, 6))
    ctk.CTkButton(frame_btns, text="Ajouter",   width=110, height=34, font=ctk.CTkFont(size=12, weight="bold"),
                  fg_color="#27AE60", hover_color="#1E8449", corner_radius=8, command=ajouter).pack(side="left", padx=4)
    ctk.CTkButton(frame_btns, text="Modifier",  width=110, height=34, font=ctk.CTkFont(size=12, weight="bold"),
                  fg_color="#2980B9", hover_color="#1A5276", corner_radius=8, command=modifier).pack(side="left", padx=4)
    ctk.CTkButton(frame_btns, text="Supprimer", width=110, height=34, font=ctk.CTkFont(size=12, weight="bold"),
                  fg_color="#E74C3C", hover_color="#922B21", corner_radius=8, command=supprimer).pack(side="left", padx=4)

    charger()