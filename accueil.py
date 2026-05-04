
import customtkinter as ctk
from tkinter import messagebox
import database as db

ROSE_FONCE  = "#7B2D4E"
VIOLET      = "#6A1040"
ROSE_PALE   = "#F3D6E4"
ROSE_CREME  = "#FDF0F5"
MAUVE       = "#C48FB0"
MAUVE_PALE  = "#EDD5E5"
BLANC       = "#FFFFFF"
TEXTE       = "#3B1A2E"
TEXTE_LT    = "#8A5070"
VERT        = "#27AE60"
ROUGE       = "#E74C3C"
OR          = "#D4A043"
BLEU        = "#1565C0"
BLEU_PALE   = "#BBDEFB"

def afficher_accueil(conteneur, admin_info, callback_onglet, callback_logout):
    for widget in conteneur.winfo_children():
        widget.destroy()

    prenom_nom = f"{admin_info[3]} {admin_info[2]}"

    header = ctk.CTkFrame(conteneur, fg_color=BLANC, height=58, corner_radius=0)
    header.pack(fill="x")
    header.pack_propagate(False)

    ctk.CTkLabel(header, text="📚  Merveilles Littéraires",
                 font=ctk.CTkFont("Georgia", 20, weight="bold"),
                 text_color=ROSE_FONCE).pack(side="left", padx=20, pady=10)

    ctk.CTkButton(header, text="Déconnexion",
                  font=ctk.CTkFont(size=11),
                  fg_color="transparent", hover_color=ROSE_PALE,
                  text_color=ROUGE, border_color=ROUGE, border_width=1,
                  corner_radius=20, width=110, height=30,
                  command=callback_logout).pack(side="right", padx=16)

    scroll = ctk.CTkScrollableFrame(conteneur, fg_color=ROSE_CREME,
                                    scrollbar_button_color=MAUVE)
    scroll.pack(fill="both", expand=True)

    _section_bienvenue(scroll)
    _section_stats(scroll)
    _section_raccourcis(scroll, callback_onglet)

def _section_bienvenue(parent):
    hero = ctk.CTkFrame(parent, fg_color=ROSE_PALE, corner_radius=16)
    hero.pack(fill="x", padx=20, pady=(20, 10))

    inner = ctk.CTkFrame(hero, fg_color="transparent")
    inner.pack(fill="x", padx=24, pady=22)

    ctk.CTkLabel(inner,
                 text="📚  Bienvenue dans Merveilles Littéraires",
                 font=ctk.CTkFont("Georgia", 22, weight="bold"),
                 text_color=ROSE_FONCE,
                 anchor="w").pack(anchor="w")

    ctk.CTkLabel(inner,
                 text="Tableau de bord — Gestion de la bibliothèque",
                 font=ctk.CTkFont("Georgia", 12, slant="italic"),
                 text_color=MAUVE,
                 anchor="w").pack(anchor="w", pady=(4, 10))

def _section_stats(parent):
    ctk.CTkLabel(parent,
                 text="📊  Statistiques",
                 font=ctk.CTkFont("Georgia", 16, weight="bold"),
                 text_color=TEXTE).pack(anchor="w", padx=24, pady=(10, 6))

    try:
        nb_l, nb_a, nb_m, nb_e, _ = db.get_stats()
    except Exception:
        nb_l = nb_a = nb_m = nb_e = 0

    frame = ctk.CTkFrame(parent, fg_color="transparent")
    frame.pack(fill="x", padx=20, pady=(0, 12))

    items = [
        ("📖", nb_l, "Livres",         ROSE_PALE,  ROSE_FONCE),
        ("✍️", nb_a, "Auteurs",         MAUVE_PALE, VIOLET),
        ("👥", nb_m, "Membres",         BLEU_PALE,  BLEU),
        ("🔄", nb_e, "Emprunts actifs", "#C8E6C9",  "#2E7D32"),
    ]

    for i, (icon, val, label, bg, fg) in enumerate(items):
        frame.columnconfigure(i, weight=1)
        card = ctk.CTkFrame(frame, fg_color=bg, corner_radius=14,
                            border_width=2, border_color=fg)
        card.grid(row=0, column=i, padx=6, sticky="ew")

        ctk.CTkLabel(card, text=icon,
                     font=ctk.CTkFont(size=26)).pack(pady=(14, 2))
        ctk.CTkLabel(card, text=str(val),
                     font=ctk.CTkFont("Georgia", 26, weight="bold"),
                     text_color=fg).pack()
        ctk.CTkLabel(card, text=label,
                     font=ctk.CTkFont(size=11),
                     text_color=TEXTE).pack(pady=(2, 14))

def _section_raccourcis(parent, callback_onglet):
    ctk.CTkLabel(parent,
                 text="🚀  Accès rapide",
                 font=ctk.CTkFont("Georgia", 16, weight="bold"),
                 text_color=TEXTE).pack(anchor="w", padx=24, pady=(4, 6))

    frame = ctk.CTkFrame(parent, fg_color="transparent")
    frame.pack(fill="x", padx=20, pady=(0, 12))

    raccourcis = [
        ("✍️", "Auteurs",  "Gérer les auteurs\nde la bibliothèque",  "  Auteurs  ",  ROSE_FONCE),
        ("📖", "Livres",   "Gérer le catalogue\nde livres",           "  Livres  ",   VIOLET),
        ("👥", "Membres",  "Gérer les membres\net abonnés",           "  Membres  ",  BLEU),
        ("🔄", "Emprunts", "Gérer les emprunts\net retours",          "  Emprunts  ", "#2E7D32"),
    ]

    for i, (icon, titre, desc, onglet, couleur) in enumerate(raccourcis):
        frame.columnconfigure(i, weight=1)

        card = ctk.CTkFrame(frame, fg_color=BLANC, corner_radius=16,
                            border_width=2, border_color=couleur,
                            cursor="hand2")
        card.grid(row=0, column=i, padx=8, sticky="nsew")

        bande = ctk.CTkFrame(card, fg_color=couleur, height=8, corner_radius=0)
        bande.pack(fill="x")

        ctk.CTkLabel(card, text=icon,
                     font=ctk.CTkFont(size=36)).pack(pady=(16, 4))
        ctk.CTkLabel(card, text=titre,
                     font=ctk.CTkFont("Georgia", 14, weight="bold"),
                     text_color=couleur).pack()
        ctk.CTkLabel(card, text=desc,
                     font=ctk.CTkFont(size=11),
                     text_color=TEXTE_LT,
                     justify="center").pack(pady=(4, 10))

        ctk.CTkButton(card, text="Ouvrir →",
                      font=ctk.CTkFont(size=12, weight="bold"),
                      fg_color=couleur, hover_color=couleur,
                      corner_radius=20, height=34,
                      command=lambda o=onglet: callback_onglet(o)
                      ).pack(pady=(0, 16), padx=16, fill="x")

        card.bind("<Button-1>", lambda e, o=onglet: callback_onglet(o))

def _section_derniers_emprunts(parent, callback_onglet):
    from datetime import date
    from tkinter import ttk

    titre_frame = ctk.CTkFrame(parent, fg_color="transparent")
    titre_frame.pack(fill="x", padx=20, pady=(4, 6))

    ctk.CTkLabel(titre_frame,
                 text="🕐  Derniers emprunts",
                 font=ctk.CTkFont("Georgia", 16, weight="bold"),
                 text_color=TEXTE).pack(side="left")

    ctk.CTkButton(titre_frame,
                  text="Voir tous →",
                  width=110, height=28,
                  font=ctk.CTkFont(size=11),
                  fg_color=ROSE_FONCE, hover_color=VIOLET,
                  corner_radius=20,
                  command=lambda: callback_onglet("  Emprunts  ")
                  ).pack(side="right", padx=4)

    frame_tree = ctk.CTkFrame(parent, fg_color=BLANC, corner_radius=12)
    frame_tree.pack(fill="x", padx=20, pady=(0, 20))

    style = ttk.Style()
    style.configure("Dash.Treeview",
                    background="#FDF0F5",
                    foreground="#3B1A2E",
                    rowheight=28,
                    fieldbackground="#FDF0F5",
                    font=("Georgia", 11))
    style.configure("Dash.Treeview.Heading",
                    background="#7B2D4E",
                    foreground="white",
                    font=("Georgia", 11, "bold"),
                    relief="flat")
    style.map("Dash.Treeview",
              background=[("selected", "#C2185B")],
              foreground=[("selected", "white")])

    colonnes = ("Livre", "Membre", "Date emprunt", "Retour prévu", "Statut")
    tree = ttk.Treeview(frame_tree, columns=colonnes,
                        show="headings", height=6,
                        style="Dash.Treeview")

    largeurs = {"Livre": 250, "Membre": 170,
                "Date emprunt": 110, "Retour prévu": 110, "Statut": 100}
    for col in colonnes:
        tree.heading(col, text=col)
        tree.column(col, width=largeurs[col])

    tree.tag_configure("en_cours", background="#FDF0F5")
    tree.tag_configure("retard",   background="#FFECEC", foreground="#C0392B")
    tree.tag_configure("rendu",    background="#F1F8E9", foreground="#2E7D32")

    try:
        emprunts = db.get_emprunts()[:8]
        for emp in emprunts:
            ligne_affichage = (emp[1], emp[2], emp[3], emp[4], emp[5])
            if emp[5] == "En cours":
                try:
                    retard = date.fromisoformat(str(emp[4])) < date.today()
                    tag = "retard" if retard else "en_cours"
                except Exception:
                    tag = "en_cours"
            else:
                tag = "rendu"
            tree.insert("", "end", values=ligne_affichage, tags=(tag,))
    except Exception as e:
        tree.insert("", "end", values=(f"Erreur : {e}", "", "", "", ""))

    tree.pack(fill="x", padx=10, pady=10)

    leg = ctk.CTkFrame(frame_tree, fg_color="transparent")
    leg.pack(fill="x", padx=10, pady=(0, 8))
    ctk.CTkLabel(leg, text="⬜ En cours",
                 font=ctk.CTkFont(size=10), text_color=TEXTE_LT).pack(side="left", padx=8)
    ctk.CTkLabel(leg, text="🔴 En retard",
                 font=ctk.CTkFont(size=10), text_color=ROUGE).pack(side="left", padx=8)
    ctk.CTkLabel(leg, text="🟢 Rendu",
                 font=ctk.CTkFont(size=10), text_color=VERT).pack(side="left", padx=8)