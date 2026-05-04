
import customtkinter as ctk
from tkinter import messagebox
import database as db
import login
import accueil
import auteurs, livres, membres, emprunts

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

try:
    test = db.get_connexion()
    test.close()
except Exception as err:
    messagebox.showerror("Connexion MySQL echouee",
        f"{err}\n\nVerifiez config.py (HOST, USER, PASSWORD, DATABASE).")
    exit()

fenetre = ctk.CTk()
fenetre.title("Gestion de Bibliotheque")
fenetre.geometry("1150x720")
fenetre.minsize(1000, 620)
fenetre.configure(fg_color="#FDF0F5")

conteneur = ctk.CTkFrame(fenetre, fg_color="transparent")
conteneur.pack(fill="both", expand=True)

tabs_widget = None
onglets_construits = False

def aller_a_onglet(nom_onglet):
    tabs_widget.set(nom_onglet)
    afficher_onglets()

def afficher_onglets():
    conteneur.pack_forget()
    tabs_widget.pack(fill="both", expand=True)

def afficher_dashboard():
    tabs_widget.pack_forget()
    conteneur.pack(fill="both", expand=True)
    accueil.afficher_accueil(
        conteneur,
        admin_info=login.admin_connecte,
        callback_onglet=aller_a_onglet,
        callback_logout=se_deconnecter
    )

def apres_login():
    global tabs_widget, onglets_construits

    if not onglets_construits:
        _construire_onglets()
        onglets_construits = True

    afficher_dashboard()

def _construire_onglets():
    global tabs_widget

    tabs_widget = ctk.CTkTabview(
        fenetre,
        anchor="nw",
        fg_color="#FDF0F5",
        segmented_button_fg_color="#EDD5E5",
        segmented_button_selected_color="#7B2D4E",
        segmented_button_selected_hover_color="#6A1040",
        segmented_button_unselected_color="#EDD5E5",
        segmented_button_unselected_hover_color="#C48FB0",
        text_color="#3B1A2E",
    )
    tabs_widget._segmented_button.configure(
        font=ctk.CTkFont("Georgia", 13, weight="bold")
    )

    tabs_widget.add("  🏠 Accueil  ")
    tabs_widget.add("  Auteurs  ")
    tabs_widget.add("  Livres  ")
    tabs_widget.add("  Membres  ")
    tabs_widget.add("  Emprunts  ")

    f_home = tabs_widget.tab("  🏠 Accueil  ")
    ctk.CTkLabel(f_home, text="",
                 font=ctk.CTkFont(size=12)).pack(pady=30)
    ctk.CTkButton(f_home,
                  text="← Retour au tableau de bord",
                  font=ctk.CTkFont("Georgia", 14, weight="bold"),
                  fg_color="#7B2D4E",
                  hover_color="#6A1040",
                  corner_radius=25,
                  height=50, width=300,
                  command=afficher_dashboard).pack()

    auteurs.charger_onglet(tabs_widget.tab("  Auteurs  "))
    livres.charger_onglet(tabs_widget.tab("  Livres  "))
    membres.charger_onglet(tabs_widget.tab("  Membres  "))
    emprunts.charger_onglet(tabs_widget.tab("  Emprunts  "))

    tabs_widget.configure(command=_surveiller_onglet_accueil)

def _surveiller_onglet_accueil():
    if tabs_widget.get() == "  🏠 Accueil  ":
        fenetre.after(50, afficher_dashboard)

def se_deconnecter():
    if messagebox.askyesno("Déconnexion", "Voulez-vous vous déconnecter ?"):
        login.admin_connecte = None
        if tabs_widget:
            tabs_widget.pack_forget()
        conteneur.pack(fill="both", expand=True)
        login.afficher_login(conteneur, apres_login)

login.afficher_login(conteneur, apres_login)

fenetre.mainloop()