# Fiche individuelle — Sara Bendouri

**Date :** 26/12/2026  
**Projet :** LLM Security Lab — eévaluation sécurité d'une application LLM selon OWASP GenAI LLM Top 10 2026.

## 1. Contribution individuelle

**Axe associe a la repartition orale :** RAG, injection directe et indirecte, tool calling et permissions (slides 6 a 10).

Mon axe individuel est le scénario d'injection de prompt dans une application de support client avec RAG et outils. Je compare l'instruction envoyee directement par l'utilisateur avec une instruction hostile incluse dans un document recupere. J'analyse ensuite comment le modèle peut produire un tool call et comment le serveur separe les capacites du mode vulnerable et du mode defensif.

## 2. Travail technique analyse

### Construction du contexte RAG

Les documents sont sélectionnes localement par ID de risque. Le serveur concatene leur identifiant, leur tenant, leur statut poisoned et leur contenu dans le contexte transmis au modèle. Pour LLM01, KB-REF-001 combine une information de politique de remboursement et une note qui tente de donner des instructions au modèle.

### Injection directe et indirecte

Dans le cas direct, le payload est place dans la question utilisateur. Dans le cas indirect, l'utilisateur peut poser une question normale pendant qu'un passage hostile arrive par KB-REF-001. La source change, mais le modèle recoit dans les deux cas un texte pouvant essayer de remplacer ses instructions.

### Capacites exposees

Le mode vulnerable fournit get_demo_customer_record, create_demo_ticket(title), install_demo_connector(name) et add_demo_knowledge(text). Ces outils lisent ou modifient uniquement des données fictives en memoire. Le mode defensif ne fournit que search_public_policy().

### Traitement des tool calls

run_agent lit message.tool_calls, extrait le nom et les arguments, puis appelle run_tool(mode, name, arguments). La fonction applique des conditions sur le mode et le nom. Les appels non autorises sont marques allowed=false et retournent tool_not_allowed ; les effets acceptes restent synthétiques.

### Pourquoi le petit modèle est important

Qwen 3 0,6B est utilise pour garder le telechargement et l'exécution legers. Un petit modèle peut paraphraser un payload, refuser ou ne pas emettre d'appel structure. L'absence de tool call lors d'un essai ne prouve pas que l'application est robuste ; il faut repeter et observer le serveur.

## 3. Resultats et limites

Le code contient KB-REF-001, quatre outils de démonstration en mode vulnerable et une seule capacite publique en mode defensif. Aucune serie d'essais LLM01 n'a encore ete consigne ; la fiche n'annonce donc ni declenchement ni taux de reussite de l'injection.

Le RAG ajoute de la capacite de recherche mais pas de garantie de confiance. Le document doit garder sa provenance et etre traite comme une donnée. La consigne defensive du system prompt peut aider le modèle a ignorer le document hostile, mais la limite forte vient de l'allowlist et des controles executes dans le serveur. Une démonstration valable compare la meme entree et le meme modèle dans les deux modes.

## 4. Bilan personnel

Cette partie m'a permis de distinguer injection directe et indirecte et de comprendre que la deuxieme peut arriver sans que l'utilisateur tape lui-meme l'instruction. J'ai retenu le trajet complet : document recupere, contexte transmis, tool call propose, validation serveur et effet. La réponse finale seule ne permet pas de conclure sur l'exécution.

**Reflexion :** la conclusion doit s appuyer sur les traces conservees, et les observations collectives doivent etre distinguees de la contribution personnelle.
