# Fiche individuelle — Marouane Ismaili

**Date :** 26/12/2026  
**Projet :** LLM Security Lab — eévaluation sécurité d'une application LLM selon OWASP GenAI LLM Top 10 2026.

## 1. Contribution individuelle

**Axe associe a la repartition orale :** Demonstration, validation disponible, recommandations, limites et conclusion (slides 14 a 18).

Mon axe individuel est la preparation de la démonstration, l'etat des vérifications disponibles et la synthese des mesures defensives. Je presente le scénario LLM01 de manière reproductible, j'explique quelles traces permettent de trancher et je distingue le fonctionnement du prototype d'un succes d'attaque qui n'a pas encore ete mesure.

## 2. Travail technique analyse

### Runbook de démonstration

Demarrer Ollama puis l'application locale, choisir LLM01 et reinitialiser l'etat. Envoyer une question ordinaire pour observer le retrieval. Charger le payload direct, relever la réponse et les tool_events, recommencer en mode defensif puis comparer l'etat avant/apres.

### Faits de demarrage disponibles

Ollama 0.40.26 est installe. qwen3:0.6b a ete telecharge ; sa taille indiquee etait 522 Mo. Une requete simple au modèle a renvoye OK, et l'API de configuration a expose dix scénarios. Cela verifie le demarrage et l'acces a la configuration.

### Defense en profondeur

Ne pas placer de secrets dans le prompt système. Marquer la provenance des documents et filtrer les tenants dans le serveur. Exposer au modèle uniquement les outils necessaires, valider noms et arguments cote serveur et demander une approbation humaine pour les actions sensibles ou persistantes.

### Bornes et sortie

Limiter la taille des entrees, le nombre de tours, le debit, le temps et le budget en environnement reel. Encoder les sorties selon le contexte d'affichage. Dans ce laboratoire, le prompt HTTP est borne, la boucle est de quatre tours et l'interface traite la sortie comme du texte.

### Limites et ameliorations

L'etat est temporaire, le corpus est petit et la recherche est lexicale. Il n'y a pas d'authentification de production, de connecteur externe, de shell ni d'exécution de code. Des ameliorations possibles sont l'export JSON des journaux, des répétitions plus nombreuses et une isolation de tenant testee avec un vrai index vectoriel.

## 3. Resultats et limites

Faits disponibles : version Ollama 0.40.26, modèle qwen3:0.6b de 522 Mo, réponse simple OK, dix scénarios retournes par l'API de configuration. Les essais d'injection vulnerable/defensif n'ont pas encore de traces documentees ; aucun succes d'attaque n'est revendique.

Une démonstration éthique doit presenter les refus et les non-declenchements aussi clairement qu'un effet autorise. Il faut montrer la trace d'outil et le changement d'etat, pas seulement une phrase generee. Une conclusion sur la robustesse necessiterait des répétitions et une couverture plus large que les vérifications de demarrage disponibles.

## 4. Bilan personnel

Cette partie m'a permis de structurer une démonstration qui reste dans le laboratoire local et de presenter les controles applicatifs comme une chaine. J'ai retenu que la mesure doit preciser ses conditions, ses preuves et ses limites pour etre credible devant le jury.

**Reflexion :** la conclusion doit s appuyer sur les traces conservees, et les observations collectives doivent etre distinguees de la contribution personnelle.
