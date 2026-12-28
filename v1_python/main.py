"""
Problèmes actuel du programme : 
 - Vérification de la saisie non instantanée
 - Bip sonore seulement à la fin de la saisie
 - Pas de réel interface
 - Texte inscrit en brut dans le code
 - Pas de système de classement pour visualiser les performances
"""

import time
import winsound

texte = """Le chômage est tout simplement un fait structurel, impossible à éliminer, il est la condition indispensable du "plein emploi précaire" dans lequel nous vivons depuis des années."""

#text="bonjour"

#Fonction permettant d'implémenter le nombre d'erreurs en fonction de la lettre
def comptabilisationErreurs(lettre):
    #Si la lettre est une clé dans le dico alors on implémente la valeur de +1
    if lettre in erreursParLettre :
        erreursParLettre [lettre] += 1
    #Si la lettre n'est pas une clé du dico alors on implémente la clé et on lui met la valeur 1
    else :
        erreursParLettre [lettre] = 1

#Fonction permettant de contourner l'erreur de longueur entre le texte saisi et le texte à recopier
def controleLongueur(saisi):
    #print(len(saisi))
    diffLongueur = len(saisi) - len(texte)
    #print (diffLongueur)
    #Si le texte à recopier est plus long que le texte saisi alors on implémente dans le texte saisi des espace pour que la longueur soit équivalente
    if diffLongueur < 0 :
        saisi += " "*abs(diffLongueur)
    return saisi

#Fonction qui actionne le contrôle d'erreur
def lettreErreur(saisi):
    saisi = controleLongueur(saisi)
    #La longueur du texte d'origine est pris comme référence
    for i in range (len(texte)):
        #Si la lettre saisie ne correspond pas à la lettre qui devrait être inscrite au même endroit dans le texte à recopier, alors on comptabilise une erreur
        if saisi[i] != texte [i]:
            comptabilisationErreurs(texte[i])
    return True

#Fonction qui calcule le nombre d'erreur total en prenant en additionnant toutes les valeurs du dictionnaire
def totalErreur(erreursParLettre):
    total = 0
    for valeur in erreursParLettre.values():
        total += valeur
    return total

#Fonction pour convertir le temps en secondes en minutes + secondes
def tempsConvertir(temps) :
    minutes = temps // 60
    secondes = temps % 60
    return(minutes, secondes)

saisieUtil = ""
erreursParLettre = {}
nbrErreur = 0

print(f"Voici le texte à recopier : \n{texte} \n")

debutChrono = time.time()

saisieUtil = input()

finChrono = time.time()
temps = finChrono - debutChrono
tempsFormate = tempsConvertir(temps)

print(f"Votre temps d'écriture :{tempsFormate[0]: .0f} minutes et{tempsFormate[1]: .2f} secondes")

lettreErreur(saisieUtil)
nbrErreur = totalErreur(erreursParLettre)

if nbrErreur == 0 :
    print ("Bravo, pas d'erreur !")
else :
    winsound.Beep(2500, 250)
    print(f"Nombre d'erreurs total : {nbrErreur}")
    print (f"Détail des erreurs : {erreursParLettre}")

