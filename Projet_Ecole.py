import json
class Matiere :
    def __init__(self, nom="", coef=1, code=0) :
        self.__code = code
        self.__nom = nom
        self.__coef = int(coef)
    
    def getCode(self): return self.__code
    def getNomMatiere(self) : return self.__nom 
    def getCoef(self) : return self.__coef
    def __str__(self): return f"{self.__nom} (Coef: {self.__coef})"

class Note :
    def __init__(self, matiere, valeur=0, type_note="") :
        self.__matiere = matiere
        self.__valeur = float(valeur)
        self.__type = type_note
        
    def getValeur(self) : return self.__valeur
    def getType(self) : return self.__type
    def getMatiere(self): return self.__matiere
    def __str__(self):
        return f"{self.__matiere.getNomMatiere()}: {self.__valeur}/20 ({self.__type})"

class Absence :
    def __init__(self, date, justifiee=False) :
        self.__date = date 
        self.__justifiee = bool(justifiee)
    
    def __str__(self):
        etat = "Justifiée" if self.__justifiee else "Non justifiée"
        return f"Date: {self.__date} ({etat})"

class Personne :
    def __init__(self, nom="", prenom="", email="") :
        self.__nom = nom 
        self.__prenom = prenom
        self.__email = email 
    def getNom(self) : return self.__nom
    def getPrenom(self) : return self.__prenom
    def getEmail(self) : return self.__email
    def __str__(self) : return f"{self.__nom} {self.__prenom}"

class Administration(Personne) :
    def __init__(self, nom="", prenom="", email="", poste="") :
        super().__init__(nom, prenom, email)
        self.__poste = poste 
    def __str__(self) : return f"{super().__str__()} | Poste : {self.__poste}"

class Enseignant(Personne) :
    def __init__(self, nom="", prenom="", email="", specialite=None) :
        super().__init__(nom, prenom, email)
        self.__specialite = specialite 
    def __str__(self): return f"{super().__str__()} | Prof de : {self.__specialite.getNomMatiere() if self.__specialite else 'Aucune'}"

class Etudiant(Personne):
    def __init__(self, nom="", prenom="", email="", CNE="", classe="",code_groupe=""):
        super().__init__(nom, prenom, email)
        self.__CNE = CNE
        self.__classe = classe
        self.__code_groupe = code_groupe
        self.__notes = []
        self.__absences = []
        
    def getCode_groupe(self) : return self.__code_groupe
    def getCNE(self): return self.__CNE
    def getClasse(self): return self.__classe
    def getNotes(self): return self.__notes
    def getAbsences(self): return self.__absences
    
    def ajouterAbsence(self, absence):
        self.__absences.append(absence)

    def ajouterNote(self, matiere, valeur, type_note):
        nouvelle_note = Note(matiere, valeur, type_note)
        self.__notes.append(nouvelle_note)
    
    def calculerMoyenne(self):
        if not self.__notes: return 0
        somme_notes = 0
        somme_coeffs = 0
        for note in self.__notes:
            matiere = note.getMatiere()
            if matiere:
                coef = matiere.getCoef()
                somme_notes += note.getValeur() * coef
                somme_coeffs += coef
        return somme_notes / somme_coeffs if somme_coeffs > 0 else 0

    def __str__(self):
        return f"Étudiant: {self.getNom()} {self.getPrenom()} (CNE: {self.__CNE})"

class Ecole:
    def __init__(self, nom_ecole):
        self.__nom = nom_ecole 
        self.__etudiants = []      
        self.__personnel = []      
        self.__filieres = []
        self.__matieres = [] 

    def getNom(self): return self.__nom
    def getEtudiants(self): return self.__etudiants # Ajout pratique pour l'interface

    def ajouterMatiere(self, matiere):
        self.__matieres.append(matiere)

    def ajouterPersonne(self, personne):
        if isinstance(personne, Etudiant): 
            self.__etudiants.append(personne)
        elif isinstance(personne, (Enseignant, Administration)):
            self.__personnel.append(personne)

    def rechercherEtudiant(self, critere):
        resultats = []
        for etudiant in self.__etudiants:
            if (critere.lower() in etudiant.getNom().lower()) or (critere.lower() == etudiant.getCNE().lower()):
                resultats.append(etudiant)
        return resultats

    def supprimerEtudiant(self, cne):
        for etudiant in self.__etudiants:
            if etudiant.getCNE() == cne:
                self.__etudiants.remove(etudiant)
                return True
        return False

    def sauvegarderDonnees(self, nom_fichier="donnees_ecole.json"):
        data = {
            "nom_ecole": self.__nom,
            "etudiants": [],
            "personnel": []
        }
        for e in self.__etudiants:
            liste_notes = [{"matiere": n.getMatiere().getNomMatiere(), "valeur": n.getValeur(), "type": n.getType()} for n in e.getNotes()]
            liste_absences = [str(a) for a in e.getAbsences()]
            
            etudiant_dict = {
                "nom": e.getNom(), "prenom": e.getPrenom(), "cne": e.getCNE(),
                "email": e.getEmail(), "classe": e.getClasse(), "code_groupe": e.getCode_groupe(),
                "notes": liste_notes, "absences": liste_absences
            }
            data["etudiants"].append(etudiant_dict)

        try:
            with open(nom_fichier, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=4, ensure_ascii=False)
        except Exception as e:
            print(f"Erreur sauvegarde : {e}")

    def chargerDonnees(self, nom_fichier="donnees_ecole.json"):
        try:
            with open(nom_fichier, 'r', encoding='utf-8') as f:
                data = json.load(f)
            self.__etudiants = [] 
            
            for e_data in data.get("etudiants", []):
                nv_etudiant = Etudiant(
                    nom=e_data.get("nom", ""), prenom=e_data.get("prenom", ""), 
                    email=e_data.get("email", ""), CNE=e_data.get("cne", ""), 
                    classe=e_data.get("classe", ""), code_groupe=e_data.get("code_groupe", "")
                )
                
                for n_data in e_data.get("notes", []):
                    # SÉCURITÉ : On vérifie que la note est bien sauvegardée sous forme de dictionnaire
                    if isinstance(n_data, dict):
                        mat_temp = Matiere(n_data.get("matiere", "Inconnue"), 1)
                        nv_etudiant.ajouterNote(mat_temp, n_data.get("valeur", 0), n_data.get("type", ""))
                
                for abs_str in e_data.get("absences", []):
                    nv_etudiant.ajouterAbsence(abs_str)
                
                self.__etudiants.append(nv_etudiant)
                
        except FileNotFoundError:
            pass # Fichier non existant, on démarre à vide

     
def afficher_menu_etudiant():
    print("\n" + "="*40)
    print("    MENU ÉTUDIANT    ")
    print("="*40)
    print("1. Consulter mes notes")
    print("2. Voir mon bulletin")
    print("3. Voir mes absences")
    print("4. Information scolaire")
    print("5. Retour au menu principal")
    print("="*40)

def afficher_menu_admin():
    print("\n" + "="*50)
    print("    MENU ADMINISTRATION    ")
    print("="*50)
    print("1. Inscrire un nouvel étudiant")
    print("2. Ajouter un membre administration/Enseignant")
    print("3. Rechercher un étudiant")
    print("4. Supprimer un étudiant")
    print("5. Ajouter une NOTE à un étudiant")
    print("6. Ajouter une ABSENCE à un étudiant")
    print("7. Afficher le classement général")
    print("8. Sauvegarder les données")
    print("9. afficher liste etudiant ")
    print("10. Retour au menu principal")
   
    print("="*50)