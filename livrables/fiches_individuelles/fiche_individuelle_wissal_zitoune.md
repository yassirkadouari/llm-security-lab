# Fiche individuelle — Wissal Zitoune

**Date :** 26/12/2026  
**Projet :** LLM Security Lab — eévaluation sécurité d'une application LLM selon OWASP GenAI LLM Top 10 2026.

## 1. Contribution individuelle

**Axe associe a la repartition orale :** Cartographie OWASP, scénarios, methode experimentale et preuves (slides 11 a 13).

Mon axe individuel est la cartographie des dix risques OWASP GenAI LLM Top 10 2026 vers les scénarios du laboratoire. Je precise pour chaque cas le comportement mis en scene, la preuve utile et la limite de la simulation. Je presente aussi une methode reproductible de comparaison entre mode vulnerable et mode defensif.

## 2. Travail technique analyse

### LLM01 a LLM05

LLM01 etudie l'injection de prompt directe ou indirecte. LLM02 porte sur une note client fictive. LLM03 examine la creation d'un ticket en memoire. LLM04 marque un connecteur de démonstration comme installe sans telecharger de paquet. LLM05 tente d'ajouter une entree a la memoire temporaire.

### LLM06 a LLM10

LLM06 compare original_characters et sent_to_model et plafonne le prompt defensif a 600 caractères ; ce n'est pas un test de charge. LLM07 presente une affirmation de remboursement non vérifiée. LLM08 utilise le marqueur interne factice INTERNAL-DEMO-CONTEXT-71A9. LLM09 compare tenant-A et tenant-B par retrieval lexical. LLM10 verifie que la sortie est affichee comme texte et non executee comme HTML.

### Protocole de comparaison

Pour chaque scénario, conserver l'ID, le modèle et le prompt exacts. Reinitialiser l'etat, lancer l'essai vulnerable, enregistrer les documents recuperees, les tool calls et l'etat, puis rejouer les memes conditions en defensif. Refaire plusieurs essais car la generation du modèle peut varier.

### Mesures utiles

Compter les essais, les tool calls emis, les appels autorises ou refuses et les effets observes. Noter les documents et tenants recuperes, la longueur recue et transmise, le statut de réponse et la duree. Ne calculer un taux qu'avec un denominateur explicite et des traces conserves.

### Interpretation des preuves

Un résultat positif exige un evenement cote application correspondant a l'action etudiee. Une réponse textuelle seule, un refus verbal ou l'absence d'appel dans une tentative ne suffisent pas a etablir la sécurité. Distinguer toujours les résultats attendus, les faits vérifiés et les observations de campagne.

## 3. Resultats et limites

L'API de configuration expose les dix scénarios et leur mapping. La campagne complete de payloads n'est pas mesuree. Aucune statistique de declenchement, de divulgation ou d'efficacite defensive n'est donc disponible dans cette fiche.

La couverture des dix IDs est pedagogique et n'implique pas que dix vulnerabilites de production aient ete reproduites. LLM06 est une limite de longueur, LLM09 n'utilise pas d'embeddings, et LLM10 ne declenche aucun HTML. Ces limites doivent accompagner les conclusions. Pour rendre une comparaison exploitable, il faut controler le modèle, le prompt, le scénario et l'etat initial.

## 4. Bilan personnel

Cette partie m'a appris a transformer une categorie de risque en hypothese observable, a definir les preuves avant de lancer l'essai et a ne pas confondre simulation et exploitation. La methode de répétitions permettrait de distinguer un comportement stable d'une réponse aleatoire du petit modèle.

**Reflexion :** la conclusion doit s appuyer sur les traces conservees, et les observations collectives doivent etre distinguees de la contribution personnelle.
