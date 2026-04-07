from tkinter import *
from tkinter import messagebox, simpledialog
from Projet_Ecole import * 

# 2. INITIALISATION DONNÉES & FENÊTRE
# ==========================================

ecole = Ecole("Mon Établissement")
ecole.chargerDonnees()

root = Tk()
root.title("Système de Gestion Scolaire")
root.geometry("900x650")
root.configure(bg="#cfd9e6")

def modern_button(parent, text, command=None, color="#7C90AD"):
    return Button(parent, text=text, width=40, height=2, bg=color, fg="white",
                  font=("Georgia", 12, "bold"), bd=0, cursor="hand2",
                  activebackground=color, command=command)

home_frame = Frame(root, bg="white")
etudiant_frame = Frame(root, bg="white")
admin_frame = Frame(root, bg="white")

for frame in (home_frame, etudiant_frame, admin_frame):
    frame.place(relwidth=1, relheight=1)

def show_home(): home_frame.tkraise()
def show_etudiant(): etudiant_frame.tkraise()
def show_admin(): admin_frame.tkraise()

# ==========================================
# 3. FONCTIONS DE LIAISON (ACTIONS INTERFACE)
# ==========================================

def action_ajouter_etudiant():
    nom = admin_entry_nom.get()
    cne = admin_entry_cne.get()
    
    if not nom or not cne:
        messagebox.showerror("Erreur", "Veuillez saisir au moins le Nom et le CNE dans le formulaire.")
        return

    # Création d'une petite fenêtre popup pour compléter
    top = Toplevel(root)
    top.title("Compléter les informations")
    top.geometry("300x350")
    top.configure(bg="white")
    
    Label(top, text=f"Ajout de {nom}", font=("Georgia", 12, "bold"), bg="white").pack(pady=10)
    
    Label(top, text="Prénom:", bg="white").pack()
    ent_prenom = Entry(top, width=25, relief="solid")
    ent_prenom.pack(pady=5)
    
    Label(top, text="Filière / Classe:", bg="white").pack()
    ent_classe = Entry(top, width=25, relief="solid")
    ent_classe.pack(pady=5)
    
    Label(top, text="Groupe:", bg="white").pack()
    ent_groupe = Entry(top, width=25, relief="solid")
    ent_groupe.pack(pady=5)

    def valider_ajout():
        nv_etudiant = Etudiant(nom, ent_prenom.get(), "", cne, ent_classe.get(), ent_groupe.get())
        ecole.ajouterPersonne(nv_etudiant)
        ecole.sauvegarderDonnees()
        messagebox.showinfo("Succès", f"Étudiant {nom} ajouté avec succès !")
        admin_entry_nom.delete(0, END)
        admin_entry_cne.delete(0, END)
        top.destroy()

    Button(top, text="Valider l'inscription", command=valider_ajout, bg="#7C90AD", fg="white", font=("Georgia", 10)).pack(pady=20)

def action_rechercher_etudiant():
    cne = admin_entry_cne.get()
    if not cne:
        messagebox.showwarning("Attention", "Veuillez entrer un CNE pour chercher.")
        return
    resultats = ecole.rechercherEtudiant(cne)
    if resultats:
        etu = resultats[0]
        infos = f"Nom: {etu.getNom()} {etu.getPrenom()}\nCNE: {etu.getCNE()}\nFilière: {etu.getClasse()}\nGroupe: {etu.getCode_groupe()}"
        messagebox.showinfo("Résultat", infos)
    else:
        messagebox.showerror("Erreur", "Aucun étudiant trouvé avec ce CNE.")

def action_supprimer_etudiant():
    cne = admin_entry_cne.get()
    if not cne:
        messagebox.showwarning("Attention", "Veuillez entrer le CNE de l'étudiant à supprimer.")
        return
    
    if messagebox.askyesno("Confirmation", f"Voulez-vous vraiment supprimer l'étudiant CNE: {cne} ?"):
        if ecole.supprimerEtudiant(cne):
            ecole.sauvegarderDonnees()
            messagebox.showinfo("Succès", "Étudiant supprimé.")
            admin_entry_cne.delete(0, END)
        else:
            messagebox.showerror("Erreur", "CNE introuvable.")

def action_afficher_classement():
    etudiants = ecole.getEtudiants()
    if not etudiants:
        messagebox.showinfo("Classement", "Aucun étudiant enregistré.")
        return
    
    classement = sorted(etudiants, key=lambda x: x.calculerMoyenne(), reverse=True)
    texte = "--- CLASSEMENT GÉNÉRAL ---\n\n"
    for i, e in enumerate(classement, 1):
        texte += f"{i}. {e.getNom()} {e.getPrenom()} - Moyenne: {e.calculerMoyenne():.2f}/20\n"
    
    messagebox.showinfo("Classement", texte)

def action_voir_bulletin():
    cne = etu_entry_cne.get()
    if not cne:
        messagebox.showwarning("Attention", "Veuillez entrer votre CNE.")
        return
    
    resultats = ecole.rechercherEtudiant(cne)
    if resultats:
        etu = resultats[0]
        texte = f"BULLETIN DE {etu.getNom()} {etu.getPrenom()}\n"
        texte += f"Filière: {etu.getClasse()} | Groupe: {etu.getCode_groupe()}\n"
        texte += "-"*40 + "\n"
        
        notes = etu.getNotes()
        if not notes:
            texte += "Aucune note disponible.\n"
        else:
            for n in notes:
                texte += f"{n.getMatiere().getNomMatiere()} : {n.getValeur()}/20\n"
        
        texte += "-"*40 + "\n"
        texte += f"MOYENNE GÉNÉRALE : {etu.calculerMoyenne():.2f}/20"
        messagebox.showinfo("Bulletin", texte)
    else:
        messagebox.showerror("Erreur", "CNE introuvable.")

def en_developpement():
    messagebox.showinfo("Info", "Cette fonctionnalité est en cours de développement !")

def action_ajouter_note():
    cne = admin_entry_cne.get()
    
    if not cne:
        messagebox.showwarning("Attention", "Veuillez entrer le CNE de l'étudiant dans le formulaire principal d'abord.")
        return
    
    # On cherche l'étudiant
    resultats = ecole.rechercherEtudiant(cne)
    if not resultats:
        messagebox.showerror("Erreur", "Aucun étudiant trouvé avec ce CNE.")
        return
        
    etu = resultats[0] # On récupère l'étudiant trouvé

    # Création de la petite fenêtre popup
    top = Toplevel(root)
    top.title(f"Ajouter note à {etu.getNom()}")
    top.geometry("300x300")
    top.configure(bg="white")
    
    Label(top, text=f"Étudiant: {etu.getNom()} {etu.getPrenom()}", font=("Georgia", 10, "bold"), bg="white").pack(pady=10)
    
    Label(top, text="Nom de la matière:", bg="white").pack()
    ent_mat = Entry(top, width=25, relief="solid")
    ent_mat.pack(pady=5)
    
    Label(top, text="Note (sur 20):", bg="white").pack()
    ent_val = Entry(top, width=25, relief="solid")
    ent_val.pack(pady=5)
    
    Label(top, text="Type (Ex: TP, Exam):", bg="white").pack()
    ent_type = Entry(top, width=25, relief="solid")
    ent_type.pack(pady=5)

    def valider_note():
        try:
            # On vérifie que la note est bien un chiffre
            valeur = float(ent_val.get())
            if valeur < 0 or valeur > 20:
                raise ValueError
        except ValueError:
            messagebox.showerror("Erreur", "La note doit être un nombre compris entre 0 et 20.")
            return

        # On crée la matière et on ajoute la note 
        nouvelle_matiere = Matiere(ent_mat.get(), 1)
        etu.ajouterNote(nouvelle_matiere, valeur, ent_type.get())
        
        # On sauvegarde dans le JSON
        ecole.sauvegarderDonnees()
        
        messagebox.showinfo("Succès", "Note ajoutée avec succès !")
        top.destroy()

    Button(top, text="Valider la note", command=valider_note, bg="#7C90AD", fg="white", font=("Georgia", 10)).pack(pady=15)

def action_ajouter_absence():
    cne = admin_entry_cne.get()
    
    if not cne:
        messagebox.showwarning("Attention", "Veuillez entrer le CNE de l'étudiant dans le formulaire principal d'abord.")
        return
    
    # On cherche l'étudiant
    resultats = ecole.rechercherEtudiant(cne)
    if not resultats:
        messagebox.showerror("Erreur", "Aucun étudiant trouvé avec ce CNE.")
        return
        
    etu = resultats[0] # On récupère l'étudiant trouvé

    # Création de la petite fenêtre popup
    top = Toplevel(root)
    top.title(f"Ajouter absence à {etu.getNom()}")
    top.geometry("300x250")
    top.configure(bg="white")
    
    Label(top, text=f"Étudiant: {etu.getNom()} {etu.getPrenom()}", font=("Georgia", 10, "bold"), bg="white").pack(pady=10)
    
    Label(top, text="Date de l'absence (ex: 28/02/2026):", bg="white").pack()
    ent_date = Entry(top, width=25, relief="solid")
    ent_date.pack(pady=5)
    
    # Utilisation d'une case à cocher pour "Justifiée"
    var_justifiee = BooleanVar() # Variable Tkinter qui stocke True ou False
    chk_justifiee = Checkbutton(top, text="Absence justifiée", variable=var_justifiee, bg="white", cursor="hand2")
    chk_justifiee.pack(pady=10)

    def valider_absence():
        date_saisie = ent_date.get()
        if not date_saisie:
            messagebox.showerror("Erreur", "Veuillez saisir une date.")
            return

        # On crée l'absence et on l'ajoute
        # (Assure que la classe Absence est bien importée de  fichier scolarite)
        nouvelle_absence = Absence(date_saisie, var_justifiee.get())
        etu.ajouterAbsence(nouvelle_absence)
        
        # On sauvegarde dans le JSON
        ecole.sauvegarderDonnees()
        
        messagebox.showinfo("Succès", "Absence ajoutée avec succès !")
        top.destroy()

    Button(top, text="Valider l'absence", command=valider_absence, bg="#7C90AD", fg="white", font=("Georgia", 10)).pack(pady=15)

def action_ajouter_personnel():
    # Création de la petite fenêtre popup
    top = Toplevel(root)
    top.title("Ajouter Admin / Enseignant")
    top.geometry("350x450")
    top.configure(bg="white")
    
    Label(top, text="Nouveau Membre du Personnel", font=("Georgia", 12, "bold"), bg="white").pack(pady=10)
    
    Label(top, text="Nom:", bg="white").pack()
    ent_nom = Entry(top, width=30, relief="solid")
    ent_nom.pack(pady=5)
    
    Label(top, text="Prénom:", bg="white").pack()
    ent_prenom = Entry(top, width=30, relief="solid")
    ent_prenom.pack(pady=5)
    
    Label(top, text="Email:", bg="white").pack()
    ent_email = Entry(top, width=30, relief="solid")
    ent_email.pack(pady=5)
    
    Label(top, text="Rôle:", bg="white").pack(pady=(10, 0))
    
    # Variable pour stocker le choix du bouton radio ("Admin" ou "Prof")
    var_role = StringVar(value="Admin")
    
    frame_radio = Frame(top, bg="white")
    frame_radio.pack(pady=5)
    Radiobutton(frame_radio, text="Administration", variable=var_role, value="Admin", bg="white", cursor="hand2").pack(side=LEFT, padx=10)
    Radiobutton(frame_radio, text="Enseignant", variable=var_role, value="Prof", bg="white", cursor="hand2").pack(side=LEFT, padx=10)
    
    # Ce champ servira soit pour le poste, soit pour la matière enseignée
    Label(top, text="Poste (si Admin) / Spécialité (si Prof):", bg="white").pack(pady=(10, 0))
    ent_info = Entry(top, width=30, relief="solid")
    ent_info.pack(pady=5)

    def valider_personnel():
        nom = ent_nom.get()
        prenom = ent_prenom.get()
        
        if not nom or not prenom:
            messagebox.showerror("Erreur", "Le nom et le prénom sont obligatoires.")
            return
        
        # Selon le choix du bouton radio, on crée l'objet correspondant
        if var_role.get() == "Admin":
            nouveau_membre = Administration(nom, prenom, ent_email.get(), poste=ent_info.get())
        else:
            # Ta classe Enseignant attend un objet Matiere pour la spécialité
            matiere_enseignee = Matiere(ent_info.get(), 1) 
            nouveau_membre = Enseignant(nom, prenom, ent_email.get(), specialite=matiere_enseignee)
            
        # On ajoute à l'école et on sauvegarde
        ecole.ajouterPersonne(nouveau_membre)
        ecole.sauvegarderDonnees()
        
        messagebox.showinfo("Succès", f"Le membre a été ajouté avec succès en tant que {var_role.get()} !")
        top.destroy()

    Button(top, text="Valider l'ajout", command=valider_personnel, bg="#7C90AD", fg="white", font=("Georgia", 10)).pack(pady=20)

def action_afficher_liste_etudiants():
    # Création de la fenêtre
    top = Toplevel(root)
    top.title("Liste des Étudiants")
    top.geometry("600x500")
    top.configure(bg="#f8f8f8")
    
    Label(top, text="Annuaire des Étudiants", font=("Georgia", 16, "bold"), bg="#f8f8f8", fg="#2c3e50").pack(pady=15)

    # --- Zone de filtres ---
    frame_filtre = Frame(top, bg="#f8f8f8")
    frame_filtre.pack(pady=5)
    
    Label(frame_filtre, text="Filière :", bg="#f8f8f8", font=("Arial", 10, "bold")).grid(row=0, column=0, padx=5)
    ent_filiere = Entry(frame_filtre, width=15, relief="solid")
    ent_filiere.grid(row=0, column=1, padx=5)
    
    Label(frame_filtre, text="Groupe :", bg="#f8f8f8", font=("Arial", 10, "bold")).grid(row=0, column=2, padx=10)
    ent_groupe = Entry(frame_filtre, width=15, relief="solid")
    ent_groupe.grid(row=0, column=3, padx=5)

    # --- Zone d'affichage (Listbox + Scrollbar) ---
    frame_liste = Frame(top, bg="white", bd=2, relief="solid")
    frame_liste.pack(pady=15, padx=20, fill=BOTH, expand=True)

    scrollbar = Scrollbar(frame_liste)
    scrollbar.pack(side=RIGHT, fill=Y)

    listbox_etudiants = Listbox(frame_liste, yscrollcommand=scrollbar.set, font=("Arial", 11), selectbackground="#7C90AD")
    listbox_etudiants.pack(side=LEFT, fill=BOTH, expand=True, padx=5, pady=5)
    scrollbar.config(command=listbox_etudiants.yview)

    # --- Logique de filtrage ---
    def filtrer_etudiants():
        listbox_etudiants.delete(0, END) # On vide la liste d'abord
        
        # On récupère les textes en minuscules pour faciliter la comparaison
        filiere_recherche = ent_filiere.get().strip().lower()
        groupe_recherche = ent_groupe.get().strip().lower()

        etudiants = ecole.getEtudiants()
        trouve = False

        for etu in etudiants:
            # Vérification des correspondances (si le champ est vide, on accepte tout)
            match_filiere = (filiere_recherche == "" or filiere_recherche == str(etu.getClasse()).lower())
            match_groupe = (groupe_recherche == "" or groupe_recherche == str(etu.getCode_groupe()).lower())

            if match_filiere and match_groupe:
                texte = f"🎓 {etu.getNom()} {etu.getPrenom()} | CNE: {etu.getCNE()} | Filière: {etu.getClasse()} | Grp: {etu.getCode_groupe()}"
                listbox_etudiants.insert(END, texte)
                trouve = True

        if not trouve:
            listbox_etudiants.insert(END, "Aucun étudiant ne correspond à ces critères.")

    # Bouton pour lancer la recherche
    Button(top, text="Filtrer / Actualiser", command=filtrer_etudiants, bg="#7C90AD", fg="white", font=("Georgia", 10, "bold")).pack(pady=10)

    # On charge tous les étudiants par défaut à l'ouverture de la fenêtre
    filtrer_etudiants()

def action_voir_notes():
    cne = etu_entry_cne.get()
    
    if not cne:
        messagebox.showwarning("Attention", "Veuillez entrer votre CNE pour voir vos notes.")
        return
    
    # Recherche de l'étudiant
    resultats = ecole.rechercherEtudiant(cne)
    if not resultats:
        messagebox.showerror("Erreur", "CNE introuvable. Veuillez vérifier votre saisie.")
        return
        
    etu = resultats[0]
    notes = etu.getNotes()

    # Création de la fenêtre d'affichage
    top = Toplevel(root)
    top.title(f"Notes de {etu.getNom()}")
    top.geometry("400x350")
    top.configure(bg="#f8f8f8")
    
    Label(top, text=f"Relevé de notes\n{etu.getNom()} {etu.getPrenom()}", font=("Georgia", 14, "bold"), bg="#f8f8f8", fg="#2c3e50").pack(pady=15)

    if not notes:
        Label(top, text="Aucune note enregistrée pour le moment.", bg="#f8f8f8", font=("Arial", 11, "italic")).pack(pady=20)
        return

    # Zone de liste pour les notes
    frame_notes = Frame(top, bg="white", bd=2, relief="solid")
    frame_notes.pack(pady=10, padx=20, fill=BOTH, expand=True)

    listbox = Listbox(frame_notes, font=("Arial", 11), selectbackground="#7C90AD", borderwidth=0)
    listbox.pack(side=LEFT, fill=BOTH, expand=True, padx=10, pady=10)

    for note in notes:
        texte = f"📘 {note.getMatiere().getNomMatiere()} : {note.getValeur()}/20  ({note.getType()})"
        listbox.insert(END, texte)

def action_voir_absences():
    cne = etu_entry_cne.get()
    
    if not cne:
        messagebox.showwarning("Attention", "Veuillez entrer votre CNE pour voir vos absences.")
        return
    
    # Recherche de l'étudiant
    resultats = ecole.rechercherEtudiant(cne)
    if not resultats:
        messagebox.showerror("Erreur", "CNE introuvable. Veuillez vérifier votre saisie.")
        return
        
    etu = resultats[0]
    absences = etu.getAbsences()

    # Création de la fenêtre d'affichage
    top = Toplevel(root)
    top.title(f"Absences de {etu.getNom()}")
    top.geometry("400x350")
    top.configure(bg="#f8f8f8")
    
    Label(top, text=f"Registre d'absences\n{etu.getNom()} {etu.getPrenom()}", font=("Georgia", 14, "bold"), bg="#f8f8f8", fg="#2c3e50").pack(pady=15)

    if not absences:
        Label(top, text="Félicitations ! Aucune absence enregistrée. 🎉", bg="#f8f8f8", fg="#27ae60", font=("Arial", 11, "bold")).pack(pady=20)
        return

    # Zone de liste pour les absences
    frame_abs = Frame(top, bg="white", bd=2, relief="solid")
    frame_abs.pack(pady=10, padx=20, fill=BOTH, expand=True)

    listbox = Listbox(frame_abs, font=("Arial", 11), selectbackground="#7C90AD", borderwidth=0)
    listbox.pack(side=LEFT, fill=BOTH, expand=True, padx=10, pady=10)

    for abs_record in absences:
        # abs_record est converti en texte automatiquement via la méthode __str__ de ta classe Absence
        texte = f"📅 {str(abs_record)}"
        listbox.insert(END, texte)

# ==========================================
# 4. INTERFACE GRAPHIQUE (VUES)
# ==========================================

# ================= HOME =================
home_frame = Frame(root)
home_frame.place(relwidth=1, relheight=1)

# Ajout de l'image de fond 
try:
    bg_image = PhotoImage(file="fond.png") 

    bg_label = Label(home_frame, image=bg_image)
    bg_label.place(x=0, y=0, relwidth=1, relheight=1)
    bg_label.image = bg_image # Indispensable pour afficher l'image
except Exception as e:
    print(f"Erreur image: {e}")
    home_frame.configure(bg="#E2E8F0")

#  L'effet d'ombre (La boîte grise décalée derrière)
shadow_frame = Frame(home_frame, bg="#CBD5E1")
shadow_frame.place(relx=0.505, rely=0.505, anchor=CENTER, width=500, height=420)

#  La carte blanche centrale par-dessus l'ombre
card_frame = Frame(home_frame, bg="white")
card_frame.place(relx=0.5, rely=0.5, anchor=CENTER, width=500, height=420)

#  Le texte et les boutons DANS la carte blanche
Label(card_frame,
      text="SYSTÈME DE\nGESTION SCOLAIRE",
      font=("Georgia", 22, "bold"),
      bg="white",
      fg="#2c3e50").pack(pady=(45, 35)) 

modern_button(card_frame, "Espace Étudiant", show_etudiant).pack(pady=12)
modern_button(card_frame, "Espace Administration", show_admin).pack(pady=12)
modern_button(card_frame, "Quitter", root.destroy, "#a4281a").pack(pady=(25, 10))

# --- ESPACE ETUDIANT ---
try:
    Label(etudiant_frame, image=bg_image).place(x=0, y=0, relwidth=1, relheight=1)
except:
    etudiant_frame.configure(bg="#E2E8F0")

# 2. L'ombre et la Carte blanche
Frame(etudiant_frame, bg="#CBD5E1").place(relx=0.505, rely=0.505, anchor=CENTER, width=500, height=450)
etu_card = Frame(etudiant_frame, bg="white")
etu_card.place(relx=0.5, rely=0.5, anchor=CENTER, width=500, height=450)

# 3. Le Contenu (On place tout dans etu_card)
Label(etu_card, text="ESPACE ÉTUDIANT", font=("Georgia", 20, "bold"), bg="white", fg="#2c3e50").pack(pady=30)

etu_form_frame = Frame(etu_card, bg="white")
etu_form_frame.pack(pady=10)

Label(etu_form_frame, text="Nom:", bg="white").grid(row=0, column=0, padx=5, pady=5)
etu_entry_nom = Entry(etu_form_frame, width=20, bd=2, relief="solid")
etu_entry_nom.grid(row=1, column=0, padx=5, pady=5)

Label(etu_form_frame, text="CNE:", bg="white").grid(row=0, column=1, padx=5, pady=5)
etu_entry_cne = Entry(etu_form_frame, width=20, bd=2, relief="solid")
etu_entry_cne.grid(row=1, column=1, padx=5, pady=5)

modern_button(etu_card, "Voir Notes", action_voir_notes).pack(pady=8)
modern_button(etu_card, "Voir Bulletin", action_voir_bulletin).pack(pady=8)
modern_button(etu_card, "Voir Absences", action_voir_absences).pack(pady=8)
modern_button(etu_card, "Retour", show_home, "#a4281a").pack(pady=(20, 10))

# --- ESPACE ADMIN ---
# 1. Ajout du fond d'écran
try:
    Label(admin_frame, image=bg_image).place(x=0, y=0, relwidth=1, relheight=1)
except:
    admin_frame.configure(bg="#E2E8F0")

# 2. L'ombre et la Carte blanche (On passe la largeur à 840)
Frame(admin_frame, bg="#CBD5E1").place(relx=0.505, rely=0.505, anchor=CENTER, width=840, height=580)
admin_card = Frame(admin_frame, bg="white")
admin_card.place(relx=0.5, rely=0.5, anchor=CENTER, width=900, height=580)

# 3. Le Contenu (On place tout dans admin_card)
Label(admin_card, text="ESPACE ADMINISTRATION", font=("Georgia", 20, "bold"), bg="white", fg="#2c3e50").pack(pady=15)

# L'ancienne carte grise devient juste un cadre intérieur pour le design
admin_inner_frame = Frame(admin_card, bg="#f8f8f8", bd=2, relief="solid")
admin_inner_frame.pack(pady=10, padx=20, fill="both", expand=True)

admin_form_frame = Frame(admin_inner_frame, bg="#f8f8f8")
admin_form_frame.pack(pady=15)

Label(admin_form_frame, text="Nom Étudiant:", bg="#f8f8f8").grid(row=0, column=0, padx=15, pady=5)
admin_entry_nom = Entry(admin_form_frame, width=25, bd=2, relief="solid")
admin_entry_nom.grid(row=1, column=0, padx=15, pady=5)

Label(admin_form_frame, text="CNE:", bg="#f8f8f8").grid(row=0, column=1, padx=15, pady=5)
admin_entry_cne = Entry(admin_form_frame, width=25, bd=2, relief="solid")
admin_entry_cne.grid(row=1, column=1, padx=15, pady=5)

# Liste des boutons avec leur fonction associée
buttons_admin = [
    ("Ajouter Étudiant", action_ajouter_etudiant),
    ("Supprimer Étudiant", action_supprimer_etudiant),
    ("Rechercher un étudiant", action_rechercher_etudiant),
    ("Afficher classement général", action_afficher_classement),
    ("Ajouter Note", action_ajouter_note),
    ("Ajouter Absence", action_ajouter_absence),
    ("Ajouter Admin/Enseignant", action_ajouter_personnel), 
    ("Afficher liste étudiants", action_afficher_liste_etudiants)
]

# C'est ici que l'ancien code posait problème ! C'est corrigé.
buttons_frame = Frame(admin_inner_frame, bg="#f8f8f8")
buttons_frame.pack(pady=10)

row_val = 0
col_val = 0

for text, func in buttons_admin:
    btn = modern_button(buttons_frame, text, command=func)
    btn.grid(row=row_val, column=col_val, padx=20, pady=10)
    col_val += 1
    if col_val > 1:
        col_val = 0
        row_val += 1

modern_button(admin_inner_frame, "Retour", show_home, "#a4281a").pack(pady=15)

# Démarrage
show_home()
root.mainloop()