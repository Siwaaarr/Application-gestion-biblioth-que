import customtkinter as ctk
from tkinter import ttk, messagebox, filedialog
from datetime import date, timedelta
import database as db

id_selectionne = None
livres_map  = {}
membres_map = {}
tri_ordre   = {}

def on_select(event):
    global id_selectionne
    sel = tree.selection()
    if not sel: return
    id_selectionne = tree.item(sel[0])["values"][0]

def charger():
    global livres_map, membres_map
    tree.delete(*tree.get_children())
    for i, ligne in enumerate(db.get_emprunts()):
        tag = "retard" if (ligne[5] == "En cours" and _est_en_retard(ligne[4])) else ("pair" if i%2==0 else "impair")
        tree.insert("", "end", values=ligne, tags=(tag,))
    liste_l = db.get_liste_livres()
    liste_m = db.get_liste_membres()
    livres_map  = {titre: lid for lid, titre in liste_l}
    membres_map = {nom: mid for mid, nom in liste_m}
    cb_livre.configure(values=list(livres_map.keys()))
    cb_membre.configure(values=list(membres_map.keys()))
    if livres_map:  var_livre.set(list(livres_map.keys())[0])
    if membres_map: var_membre.set(list(membres_map.keys())[0])
    maj_stats()

def _est_en_retard(date_prevue):
    try:
        return date.fromisoformat(str(date_prevue)) < date.today()
    except Exception:
        return False

def trier_colonne(col):
    lignes = [(tree.set(k, col), k) for k in tree.get_children("")]
    inverse = tri_ordre.get(col, False)
    lignes.sort(reverse=inverse)
    for i, (_, k) in enumerate(lignes):
        tree.move(k, "", i)
    tri_ordre[col] = not inverse
    for c in ("ID","Livre","Membre","Date emprunt","Retour prevu","Statut"):
        arrow = " ▲" if (c==col and not inverse) else (" ▼" if c==col else "")
        tree.heading(c, text=c+arrow)

def ajouter():
    livre_id  = livres_map.get(var_livre.get())
    membre_id = membres_map.get(var_membre.get())
    if not livre_id or not membre_id:
        messagebox.showerror("Erreur de validation", "Selectionnez un livre et un membre."); return
    try:
        db.ajouter_emprunt(livre_id, membre_id, e_date_emp.get().strip(), e_date_ret.get().strip())
        charger(); vider_formulaire()
        messagebox.showinfo("Succes", "Emprunt enregistre avec succes !")
    except Exception as e:
        messagebox.showerror("Erreur base de donnees", str(e))

def marquer_retour():
    if not id_selectionne:
        messagebox.showwarning("Attention", "Selectionnez un emprunt."); return
    if messagebox.askyesno("Confirmation", f"Marquer retourne aujourd'hui ({date.today()}) ?"):
        try:
            db.retourner_livre(id_selectionne, str(date.today()))
            charger(); vider_formulaire()
        except Exception as e:
            messagebox.showerror("Erreur", str(e))

def supprimer():
    if not id_selectionne:
        messagebox.showwarning("Attention", "Selectionnez un emprunt."); return
    if messagebox.askyesno("Confirmation de suppression", "Voulez-vous vraiment supprimer cet emprunt ?"):
        try:
            db.supprimer_emprunt(id_selectionne); charger(); vider_formulaire()
        except Exception as e:
            messagebox.showerror("Erreur", str(e))

def exporter_csv():
    fichier = filedialog.asksaveasfilename(defaultextension=".csv",
        filetypes=[("Fichier CSV","*.csv")], title="Exporter les emprunts")
    if not fichier: return
    lignes = [tree.item(k)["values"] for k in tree.get_children()]
    db.export_csv(fichier, ["ID","Livre","Membre","Date emprunt","Retour prevu","Statut"], lignes)
    messagebox.showinfo("Export CSV", f"Exporte dans :\n{fichier}")

def vider_formulaire():
    global id_selectionne
    id_selectionne = None
    e_date_emp.delete(0,"end"); e_date_emp.insert(0, str(date.today()))
    e_date_ret.delete(0,"end"); e_date_ret.insert(0, str(date.today() + timedelta(days=14)))
    for s in tree.selection(): tree.selection_remove(s)

def maj_stats():
    lignes = [tree.item(k)["values"] for k in tree.get_children()]
    nb_total   = len(lignes)
    nb_cours   = sum(1 for l in lignes if l[5] == "En cours")
    nb_retard  = sum(1 for l in lignes if l[5] == "En cours" and _est_en_retard(l[4]))
    lbl_stats.configure(text=f"Total : {nb_total}  |  En cours : {nb_cours}  |  En retard : {nb_retard}")

def charger_onglet(parent):
    global tree, cb_livre, cb_membre, var_livre, var_membre
    global e_date_emp, e_date_ret, lbl_stats

    top = ctk.CTkFrame(parent, fg_color="transparent")
    top.pack(fill="x", padx=8, pady=(10,4))
    ctk.CTkLabel(top, text="Gestion des Emprunts",
                 font=ctk.CTkFont("Georgia", 16, weight="bold"),
                 text_color="#4A1040").pack(side="left")
    ctk.CTkButton(top, text="⬇ Exporter CSV", width=130, height=30,
                  font=ctk.CTkFont(size=12), fg_color="#1565C0", hover_color="#0D47A1",
                  corner_radius=8, command=exporter_csv).pack(side="right", padx=4)

    barre = ctk.CTkFrame(parent, fg_color="transparent")
    barre.pack(fill="x", padx=8, pady=(0,4))
    lbl_stats = ctk.CTkLabel(barre, text="", font=ctk.CTkFont(size=11), text_color="#6A1040")
    lbl_stats.pack(side="right", padx=8)

    frame_table = ctk.CTkFrame(parent, fg_color="transparent")
    frame_table.pack(fill="both", expand=True, padx=8, pady=(0,6))
    style = ttk.Style()
    style.configure("Treeview", background="#FDF0F5", foreground="#3B1A2E",
                    rowheight=26, fieldbackground="#FDF0F5",
                    bordercolor="#C48FB0", borderwidth=1, font=("Georgia", 11))
    style.configure("Treeview.Heading", background="#7B2D4E", foreground="white",
                    font=("Georgia", 11, "bold"), relief="flat")
    style.map("Treeview", background=[("selected","#C2185B")], foreground=[("selected","white")])

    colonnes = ("ID","Livre","Membre","Date emprunt","Retour prevu","Statut")
    tree = ttk.Treeview(frame_table, columns=colonnes, show="headings", height=11)
    largeurs = {"ID":45,"Livre":200,"Membre":160,"Date emprunt":100,"Retour prevu":100,"Statut":100}
    for col in colonnes:
        tree.heading(col, text=col, command=lambda c=col: trier_colonne(c))
        tree.column(col, width=largeurs[col])
    tree.tag_configure("pair",   background="#FDF0F5")
    tree.tag_configure("impair", background="#F3D6E4")
    tree.tag_configure("retard", background="#FFECEC", foreground="#C0392B")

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
    frame_form.pack(fill="x", padx=8, pady=(0,6))
    l1 = ctk.CTkFrame(frame_form, fg_color="transparent")
    l1.pack(fill="x", padx=10, pady=(8,4))
    ctk.CTkLabel(l1, text="Livre *",  font=ctk.CTkFont(size=12), width=65).pack(side="left")
    var_livre  = ctk.StringVar()
    cb_livre   = ctk.CTkComboBox(l1, variable=var_livre, width=220, font=ctk.CTkFont(size=12), border_color="#9B7BA0")
    cb_livre.pack(side="left", padx=(0,14))
    ctk.CTkLabel(l1, text="Membre *", font=ctk.CTkFont(size=12), width=65).pack(side="left")
    var_membre = ctk.StringVar()
    cb_membre  = ctk.CTkComboBox(l1, variable=var_membre, width=200, font=ctk.CTkFont(size=12), border_color="#9B7BA0")
    cb_membre.pack(side="left")

    l2 = ctk.CTkFrame(frame_form, fg_color="transparent")
    l2.pack(fill="x", padx=10, pady=(0,8))
    ctk.CTkLabel(l2, text="Date emprunt\n(AAAA-MM-JJ)", font=ctk.CTkFont(size=12), width=120).pack(side="left")
    e_date_emp = ctk.CTkEntry(l2, width=130, font=ctk.CTkFont(size=12), border_color="#9B7BA0", corner_radius=6)
    e_date_emp.insert(0, str(date.today()))
    e_date_emp.pack(side="left", padx=(0,14))
    ctk.CTkLabel(l2, text="Retour prevu\n(AAAA-MM-JJ)", font=ctk.CTkFont(size=12), width=120).pack(side="left")
    e_date_ret = ctk.CTkEntry(l2, width=130, font=ctk.CTkFont(size=12), border_color="#9B7BA0", corner_radius=6)
    e_date_ret.insert(0, str(date.today() + timedelta(days=14)))
    e_date_ret.pack(side="left")

    frame_btns = ctk.CTkFrame(parent, fg_color="transparent")
    frame_btns.pack(fill="x", padx=8, pady=(0,6))
    ctk.CTkButton(frame_btns, text="Enregistrer",    width=130, height=34, font=ctk.CTkFont(size=12, weight="bold"),
                  fg_color="#27AE60", hover_color="#1E8449", corner_radius=8, command=ajouter).pack(side="left", padx=4)
    ctk.CTkButton(frame_btns, text="Marquer retour", width=140, height=34, font=ctk.CTkFont(size=12, weight="bold"),
                  fg_color="#8E44AD", hover_color="#6C3483", corner_radius=8, command=marquer_retour).pack(side="left", padx=4)
    ctk.CTkButton(frame_btns, text="Supprimer",      width=110, height=34, font=ctk.CTkFont(size=12, weight="bold"),
                  fg_color="#E74C3C", hover_color="#922B21", corner_radius=8, command=supprimer).pack(side="left", padx=4)

    charger()