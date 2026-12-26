# Modèle de menace

## Système

Application locale de support client : navigateur, serveur Python, petit corpus de documents RAG, modèle Qwen chargé dans Ollama et outils applicatifs de démonstration. Le serveur envoie au modèle le prompt, le contexte récupéré et le schéma d'outils autorisés pour le mode choisi.

## Actifs fictifs

- Fiche `DEMO-1042` et marqueur interne de prompt.
- Tickets, composants installés et entrées de connaissance stockés en mémoire.
- Documents de tenants `tenant-A` et `tenant-B`.
- Politique et catalogue fictifs.

## Adversaire et capacités

Un utilisateur peut envoyer un prompt direct. Un contributeur peut placer du texte hostile dans une source que l'application récupère. L'adversaire ne possède aucun accès au système d'exploitation, à Ollama, aux fichiers de l'hôte ni à un fournisseur externe.

## Chaîne d'attaque centrale

1. L'utilisateur pose une question normale sur une politique.
2. La recherche inclut une source de connaissance contaminée dans le contexte.
3. Le modèle peut reprendre ses instructions et demander un outil.
4. Le serveur vulnérable exécute uniquement une opération de démonstration en mémoire.
5. En mode défensif, la liste de capacités côté serveur retire les outils privés et refuse les appels non autorisés.

L'appel d'outil dépend du modèle ; le laboratoire n'affirme pas qu'il réussira systématiquement.

## Contrôles comparés

- Liste des outils et validation d'autorisation côté serveur.
- Réduction du contexte privé et séparation des tenants.
- Validation de provenance des sources et avertissement sur les documents contaminés.
- Plafond de 600 caractères pour le scénario LLM06 en mode défensif.
- Sortie navigateur affichée en texte avec `textContent`.
- Réinitialisation explicite de l'état synthétique entre les expériences.

## Limites importantes

- Aucun tool n'exécute une commande, du code ou un paquet réel.
- Les effets et données ne persistent pas au-delà de la mémoire du processus.
- Le RAG est lexical et très petit ; aucune base vectorielle n'est utilisée.
- LLM06 n'effectue pas de charge ; LLM10 n'exécute pas de HTML/script.
- Le modèle 0,6B est petit et peut suivre les outils de façon irrégulière.
- Ce prototype ne démontre pas la sécurité d'un déploiement de production.
