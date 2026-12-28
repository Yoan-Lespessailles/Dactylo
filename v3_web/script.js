const saisie = document.getElementById('saisie');

const texte = document.getElementById('texte');
const texteReference = texte.textContent;
console.log(texteReference);
// console.log(texteReference[0])

const afficherNbErreurs = document.getElementById('compteur_erreurs');

const afficherDetailErreurs = document.getElementById('detail_erreurs');

const afficherChrono = document.getElementById('chrono');

let tempsEcoule = 0; // temps en secondes
let intervalleChrono = null;
let position = 0;
let nbrErreur = 0;
let erreursParLettre = {};

// Utilisation de setInterval avec un délai  de 1000ms
// function demarrerChrono(){

// }

// function finChrono(){

// }

function comptabilisationErreurs(lettre) {
  if (Object.hasOwn(erreursParLettre, lettre)) { // Object.hasOwn() retourne true si l'objet défini possède la propriété indiquée comme propriété propre
    erreursParLettre[lettre] += 1;
  } else {
    erreursParLettre[lettre] = 1;
  }
}

function visualiserErreurs(erreursParLettre) {

  let paires = Object.entries(erreursParLettre); // Object.entries() retourne un tableau contenant les paires clé-valeur des propriétés propres énumérables d'un objet
  // Classement par ordre décroissant
  paires.sort((a, b) => b[1] - a[1]);

  let htmlContent = '<ul class="list-group mt-3 mx-5">';

  for (const [lettre, totalErreurs] of paires) {
    console.log(`${lettre} : ${totalErreurs} erreur(s)`);
    htmlContent += `<li class="list-group-item d-flex justify-content-around align-items-center">
      <strong>${lettre}</strong>
      <span class="badge bg-danger rounded-pill">${totalErreurs} erreur(s)</span>
    </li>`;
  }

  htmlContent += '</ul>';
  afficherDetailErreurs.innerHTML = htmlContent;
}



console.log(`Position : ${position}`);

saisie.addEventListener('keydown', (event) => {

  console.log(event.key);

  if (event.key.length > 1) {
    console.log(`Longueur touche : ${event.key.length}`);

    if (event.key === "Backspace") {
      position = Math.max(0, position - 1);
      console.log(`Position : ${position}`);
    }

    if (event.key === "Enter" || position > texteReference.length) {
      console.log(`Nbr d'erreurs : ${nbrErreur}`);
      visualiserErreurs(erreursParLettre);
    }

  } else if (event.key != texteReference[position]) {
    nbrErreur++;
    afficherNbErreurs.textContent = nbrErreur;
    console.log(`Erreur : ${nbrErreur}`);

    comptabilisationErreurs(texteReference[position]);

    position++;
    console.log(`Position : ${position}`);

  } else {
    position++;
    console.log(`Position : ${position}`);
  }

})


