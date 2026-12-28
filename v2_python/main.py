import msvcrt
import time
import winsound

# Fonction permettant d'implémenter le nombre d'erreurs en fonction de la lettre
def comptabilisationErreurs(lettre):
    # Si la lettre est une clé dans le dico alors on implémente la valeur de +1
    if lettre in erreursParLettre :
        erreursParLettre [lettre] += 1
    # Si la lettre n'est pas une clé du dico alors on implémente la clé et on lui met la valeur 1
    else :
        erreursParLettre [lettre] = 1

# Fonction pour convertir le temps en secondes en minutes + secondes
def tempsConvertir(temps) :
    minutes = temps // 60
    secondes = temps % 60
    return(minutes, secondes)


# On récupère le texte dans le fichier text.txt
with open("v2_python/texte.txt", "r", encoding="utf8") as f:
    texte = f.read()

erreursParLettre = {}
nbrErreur = 0
# Position : l'endroit où l'utilisateur se trouve
position = 0
# Saisie : ce qu'à saisit l'utilisateur depuis le début
saisie = ""

print(f"Texte à taper : \n{texte}")

debutChrono = time.time()

# Tant que le texte saisie par l'utilisateur est inférieur à la taille du texte de référence, on reste dans la boucle
while position < len(texte):
    # Récupération de la touche appuyée par l'utilisateur
    touche = msvcrt.getwch()
    
    if touche == "\x1b":  # Touche Échap, pour quitter la boucle, notamment lors des tests
        break
    
    # Possibilité de corriger ses erreurs en temps réel
    if touche == "\b" : #Touche retour en arrière
        # Revenir à la position n-1 sans aller en dessous de 0
        position = max(0, position - 1)
        # Récupération de toute la saisie de l'utilisateur en enlevant le dernier caractère
        saisie = saisie[:-1]
        # Affichage de la saisie de l'utilisateur depuis le début et on lui permet de compléter la suite du texte
        print("\r" + saisie + " ", end="", flush=True)
        print("\b", end="", flush=True)
        # Retourne au début de la boucle
        continue
        
    # Implémentation de saisie en fonction de la touche appuyée par l'utilisateur
    saisie += touche
    # Affichage de la saisie complète
    print(touche, end="", flush=True)
    
    # Récupération de la lettre de référence à telle position    
    lettreAttendue = texte[position]    
    
    # Si la touche appuyée par l'utilisateur ne correspond pas à ce qui devrait être saisi alors on indique une erreur
    if touche != lettreAttendue:
        print(f"\nErreur, lettre appuyée : {touche} - lettre attendue : {lettreAttendue}")
        winsound.Beep(2500, 250)
        # Implémentation d'une erreur
        nbrErreur += 1
        print(f"Nombre d'erreurs actuel : {nbrErreur}")
        # On comptabilise les nombre d'erreurs et les lettres associées
        comptabilisationErreurs(lettreAttendue)
        # Réaffichage du texte
        print(texte)
        # Réaffichage de la saisie complète de l'utilisateur
        print(saisie, end="", flush=True)
    
    # Implémentation de la position
    position += 1

finChrono = time.time()
temps = finChrono - debutChrono
tempsFormate = tempsConvertir(temps)
# Trie des erreurs pour afficher les plus importantes d'abord
erreursTriees = dict(sorted(erreursParLettre.items(), key=lambda item: item[1], reverse=True))


print(f"\nVotre temps d'écriture :{tempsFormate[0]: .0f} minutes et{tempsFormate[1]: .2f} secondes")

if nbrErreur == 0 :
    print ("Bravo, pas d'erreur !")
else :
    print(f"Nombre d'erreurs total : {nbrErreur}")
    print (f"Détail des erreurs : {erreursTriees}")


# A retenir de la syntaxe de print : 
# "\r" : Replace le curseur au début de la ligne actuelle, sans effacer son contenu
# "\b" : Recule le curseur d’une position, sans effacer le caractère
# " " : Écrit un espace qui remplace le caractère à cette position
# end="" : Empêche print d’ajouter un retour à la ligne
# flush=True : Force l’affichage immédiat
