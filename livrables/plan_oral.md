# Plan oral detaille ? presentation technique de 17 a 20 minutes

## Yassir Kadouari ? diapositives 1 a 5 (environ 4 minutes)

- **1?2 :** poser le probleme : une application LLM combine une question, des documents et des outils. Presenter l objectif de comparer les protections serveur.
- **3 :** definir RAG, prompt injection, tool call et allowlist. RAG recherche un document, l ajoute au contexte, puis le modele genere une reponse.
- **4 :** decrire l adversaire et les actifs fictifs. Preciser que les effets restent dans la memoire du serveur local.
- **5 :** expliquer navigateur, API Python, corpus, Ollama/Qwen et outils. La reponse du modele repasse par une verification du serveur.

## Sara Bendouri ? diapositives 6 a 11 (environ 5 a 6 minutes)

- **6 :** expliquer les cinq etapes du RAG dans le prototype et sa recherche simplifiee par ID de risque.
- **7 :** montrer la difference entre une consigne tapee directement et une instruction incluse dans KB-REF-001.
- **8 :** presenter le contenu envoye a Ollama et distinguer texte final et message.tool_calls.
- **9 :** raconter l attaque LLM01. L equipe rapporte un essai reussi ; montrer la trace exacte et l effet constate.
- **10?11 :** comparer les listes d outils des deux modes et expliquer les limites HTTP, prompt, tours, stream et temperature.

## Wissal Zitoune ? diapositives 12 a 15 (environ 4 a 5 minutes)

- **12?13 :** parcourir LLM01?LLM10, leurs scenarios et leurs limites : cas synth?tiques, pas de test de charge, embeddings absents et sortie texte.
- **14 :** decrire la comparaison repetee avec meme modele, prompt et etat initial. Le taux d attaque se calcule avec effets confirmes divises par le nombre d essais.
- **15 :** montrer quelles preuves sauvegarder : prompt, documents et tenants, tool call, decision allowed et changement d etat.

## Marouane Ismaili ? diapositives 16 a 20 (environ 4 a 5 minutes)

- **16 :** distinguer demarrage valide, configuration presente et observation de l attaque declaree reussie.
- **17 :** expliquer le moindre privilege, les validations serveur et la journalisation.
- **18?19 :** repondre aux questions probables sur le modele leger, le prompt systeme, la simulation locale et les limites de generalisation.
- **20 :** conclure : le modele propose, mais l application autorise ou refuse l effet.

## Points a documenter apres la demonstration

Pour l essai reussi, relever le mode, le prompt exact, le document recupere, le nom et les arguments de l outil, la valeur allowed, la reponse et l etat avant/apres. Ne pas annoncer de taux sans repetitions tracees.
