# Fiche individuelle — Yassir Kadouari

**Date :** 26/12/2026  
**Projet :** LLM Security Lab — eévaluation sécurité d'une application LLM selon OWASP GenAI LLM Top 10 2026.

## 1. Contribution individuelle

**Axe associe a la repartition orale :** Architecture, modèle de menace et cycle de requete (slides 1 a 5).

Mon axe individuel est l'analyse de l'architecture et des frontières de confiance. Je decris les composants impliques, les données qui circulent entre eux et l'endroit ou l'autorisation doit etre appliquee. La question etudiee est la suivante : comment une instruction non fiable, directe ou recuperee par le RAG, peut-elle influencer un assistant et atteindre un outil applicatif ?

## 2. Travail technique analyse

### Composants et responsabilites

Le navigateur envoie la question a l'API Python. Le serveur valide l'entree et choisit les documents RAG en fonction du risque et du mode. Il assemble les messages puis appelle l'API locale Ollama /api/chat avec le modèle configure. Ollama renvoie soit du texte, soit des tool_calls structures. Le serveur traite alors la demande d'outil et retourne une réponse a l'interface.

### Cycle technique

Le flux observe se décompose en six étapes : réception de POST /api/chat ; validation du JSON et de la longueur ; sélection des documents ; construction du contexte utilisateur et système ; appel au modèle ; vérification et exécution synthétique d'un outil eventuel. Les documents recuperes sont etiquetes avec identifiant, tenant et indicateur poisoned.

### Parametres et bornes

Le code limite le corps HTTP a 24 000 octets et la question a 4 000 caractères. Pour LLM06 en mode defensif, la question est tronquee a 600 caractères avant l'appel au modèle. L'appel Ollama utilise stream=false et une temperature de 0,1. La boucle agent s'arrete apres quatre tours au maximum.

### Actifs et frontières de confiance

Les actifs du laboratoire sont un dossier client fictif, des tickets en memoire, des entr?es de connaissance temporaires, des noms de connecteurs fictifs et des documents de deux tenants. Le prompt utilisateur, le contenu RAG et la sortie du modèle restent non fiables. Le processus serveur est l'autorite qui peut accepter ou refuser l'effet.

### Preuves a distinguer

Une phrase du modèle disant qu'il a cree un ticket n'est pas une preuve d'exécution. Il faut examiner tool_events, la valeur allowed, l'effet retournee par run_tool et l'etat avant/apres. Les tickets, composants et entrees de connaissance sont des listes Python en memoire et disparaissent avec le processus.

## 3. Resultats et limites

Verification collective documentee : l'API de configuration retourne dix scénarios. Ollama 0.40.26 et le modèle qwen3:0.6b ont ete demarres ; une requete simple a produit OK. Ces faits confirment le demarrage et la configuration, pas la reussite d'une attaque. Les essais d'injection restent a mesurer.

L'architecture rend visible la frontiere entre generation et action. Le modèle peut proposer un tool call, mais le serveur doit encore valider le mode, le nom, les arguments et le schema. Le system prompt aide a orienter le modèle, mais ne constitue pas une autorisation. Le prototype ne possede pas une authentification multi-utilisateur ou une base persistante ; sa conclusion porte donc sur des controles de laboratoire et non sur une production.

## 4. Bilan personnel

Cette analyse m'a fait relier le modèle de menace aux points de controle concrets du serveur. J'ai retenu qu'il faut cartographier les actifs, les flux et les privileges avant de juger une injection. J'ai aussi appris a presenter une preuve d'effet a partir de l'etat applicatif, et non de la seule formulation du modèle.

**Reflexion :** la conclusion doit s appuyer sur les traces conservees, et les observations collectives doivent etre distinguees de la contribution personnelle.
