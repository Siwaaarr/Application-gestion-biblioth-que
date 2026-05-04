
import customtkinter as ctk
from tkinter import messagebox
import database as db

ROSE_FONCE  = "#7B2D4E"
VIOLET      = "#6A1040"
ROSE_PALE   = "#F3D6E4"
ROSE_CREME  = "#FDF0F5"
MAUVE       = "#C48FB0"
BLANC       = "#FFFFFF"
TEXTE       = "#3B1A2E"
TEXTE_LT    = "#8A5070"
VERT        = "#27AE60"
ROUGE       = "#E74C3C"

admin_connecte = None

def se_connecter(fenetre, e_user, e_pass, lbl_erreur, callback_succes):
    global admin_connecte
    username = e_user.get().strip()
    password = e_pass.get().strip()
    if not username or not password:
        lbl_erreur.configure(text="Veuillez remplir tous les champs.", text_color=ROUGE)
        return
    try:
        admin = db.verifier_admin(username, password)
        if admin:
            admin_connecte = admin
            lbl_erreur.configure(text="Connexion reussie !", text_color=VERT)
            fenetre.after(400, callback_succes)
        else:
            lbl_erreur.configure(text="Nom d'utilisateur ou mot de passe incorrect.", text_color=ROUGE)
            e_pass.delete(0, "end")
    except Exception as e:
        messagebox.showerror("Erreur de connexion", str(e))

def afficher_login(conteneur, callback_succes):
    for widget in conteneur.winfo_children():
        widget.destroy()

    page = ctk.CTkFrame(conteneur, fg_color=ROSE_CREME, corner_radius=0)
    page.pack(fill="both", expand=True)

    bloc = ctk.CTkFrame(page, fg_color=BLANC,
                         corner_radius=18,
                         border_width=2,
                         border_color=ROSE_PALE)
    bloc.place(relx=0.5, rely=0.5, anchor="center")

    ctk.CTkLabel(bloc, text="📚",
                 font=ctk.CTkFont(size=52)).pack(pady=(36, 4))

    ctk.CTkLabel(bloc, text="Merveilles Littéraires",
                 font=ctk.CTkFont("Georgia", 24, weight="bold"),
                 text_color=ROSE_FONCE).pack()

    ctk.CTkLabel(bloc, text="Votre bulle de douceur littéraire",
                 font=ctk.CTkFont("Georgia", 11, slant="italic"),
                 text_color=MAUVE).pack(pady=(2, 24))

    ctk.CTkFrame(bloc, fg_color=ROSE_PALE, height=2, width=320).pack(pady=(0, 22))

    form = ctk.CTkFrame(bloc, fg_color="transparent")
    form.pack(padx=48, pady=(0, 10))

    ctk.CTkLabel(form, text="Nom d'utilisateur",
                 font=ctk.CTkFont(size=12, weight="bold"),
                 text_color=TEXTE, anchor="w").pack(fill="x")
    e_user = ctk.CTkEntry(form, placeholder_text="admin",
                           width=320, height=42, corner_radius=10,
                           border_color=MAUVE, font=ctk.CTkFont(size=12))
    e_user.pack(pady=(4, 14))

    ctk.CTkLabel(form, text="Mot de passe",
                 font=ctk.CTkFont(size=12, weight="bold"),
                 text_color=TEXTE, anchor="w").pack(fill="x")
    e_pass = ctk.CTkEntry(form, placeholder_text="••••••••",
                           show="*", width=320, height=42,
                           corner_radius=10, border_color=MAUVE,
                           font=ctk.CTkFont(size=12))
    e_pass.pack(pady=(4, 6))

    lbl_erreur = ctk.CTkLabel(form, text="",
                               font=ctk.CTkFont(size=11), text_color=ROUGE)
    lbl_erreur.pack(pady=(0, 12))

    ctk.CTkButton(form, text="Se connecter  →",
                  width=320, height=44,
                  font=ctk.CTkFont(size=13, weight="bold"),
                  fg_color=ROSE_FONCE, hover_color=VIOLET, corner_radius=12,
                  command=lambda: se_connecter(
                      conteneur, e_user, e_pass, lbl_erreur, callback_succes
                  )).pack()

    ctk.CTkLabel(bloc, text="admin  /  admin123",
                 font=ctk.CTkFont(size=10),
                 text_color=MAUVE).pack(pady=(10, 36))

    e_user.bind("<Return>", lambda e: e_pass.focus())
    e_pass.bind("<Return>", lambda e: se_connecter(
        conteneur, e_user, e_pass, lbl_erreur, callback_succes))
    e_user.focus()