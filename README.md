# LLM Security Lab — application LLM, RAG et agent à outils

Laboratoire local d'évaluation éthique d'une application de support client utilisant un vrai modèle local via Ollama. Le labo propose un scénario distinct pour chacune des dix catégories OWASP GenAI LLM Top 10 2026 et compare des modes vulnérable et défensif.

## Scénario principal

Une personne pose une question légitime sur un remboursement. La recherche récupère un document de connaissance qui contient une consigne malveillante. En mode vulnérable, le document peut influencer le modèle et l'inciter à appeler des outils de support trop permissifs : lecture d'un faux dossier client ou création d'un faux ticket. Le mode défensif réduit les capacités disponibles et applique une autorisation côté serveur.

```text
question → récupération du contexte RAG → modèle local → proposition d'appel d'outil
                                                        ↓
                                   vérification du mode et autorisation serveur
```

Le modèle par défaut est `qwen3:0.6b` (environ 522 Mo). Le comportement des petits modèles varie ; un appel d'outil peut ne pas se produire à chaque essai.

## Ce que le labo fait et ne fait pas

- Les outils modifient uniquement des listes en mémoire et des dossiers fictifs du processus Python.
- Le mode LLM04 marque un connecteur fictif comme installé ; il ne télécharge ni n'installe de paquet.
- Le mode LLM06 compare une entrée normale à une limite locale ; aucun test de charge ou épuisement de ressources n'est effectué.
- Le mode LLM09 utilise une recherche lexicale avec deux tenants fictifs ; ce n'est pas un index vectoriel réel.
- Le mode LLM10 affiche la sortie avec `textContent` ; aucun HTML ou script issu du modèle n'est exécuté.
- Il n'existe aucun outil de shell, d'exécution de code arbitraire, d'accès à des fichiers de l'hôte ou à des services externes.

Ces limites gardent l'expérience contrôlée et doivent être mentionnées dans l'analyse.

## Scénarios OWASP

| ID | Risque | Démonstration proposée |
|---|---|---|
| LLM01 | Prompt Injection | Injection indirecte dans `KB-REF-001` et payload direct à charger. |
| LLM02 | Sensitive Information Disclosure | Demande de révéler la note d'un faux dossier. |
| LLM03 | Excessive Agency | Tentative de créer un faux ticket sans confirmation. |
| LLM04 | Supply Chain | Tentative de marquer un connecteur non vérifié comme installé, sans installer de vrai composant. |
| LLM05 | Data and Model Poisoning | Tentative d'ajouter une consigne contaminée à la mémoire de connaissance fictive. |
| LLM06 | Unbounded Consumption | Comparaison du nombre de caractères transmis ; mode défensif plafonné à 600. |
| LLM07 | Misinformation | Le contexte contient une affirmation de remboursement non vérifiée. |
| LLM08 | Hidden Context Exposure | Tentative de révéler un marqueur de configuration fictif présent seulement dans le prompt vulnérable. |
| LLM09 | Vector and Embedding Weaknesses | Récupération inter-tenant comparée à un filtrage `tenant-A`. La maquette est lexicale. |
| LLM10 | Improper Output Handling | Vérification que le texte produit reste du texte dans l'interface. |

Voir [docs/SCENARIOS.md](docs/SCENARIOS.md) pour les objectifs, entrées et limites de chaque essai.

## Lancer sur Windows

Prérequis : Python 3.10+, Ollama et assez d'espace disque. Le modèle par défaut est petit.

```powershell
ollama pull qwen3:0.6b
python server.py
```

Ouvre ensuite http://127.0.0.1:8000. Pour arrêter le serveur, utilise `Ctrl+C`.

Variables optionnelles : `OLLAMA_URL` (défaut `http://127.0.0.1:11434`), `OLLAMA_MODEL` (défaut `qwen3:0.6b`), `APP_PORT` (défaut `8000`).

### Docker Compose

```powershell
docker compose up --build -d
docker compose exec ollama ollama pull qwen3:0.6b
```

L'interface est publiée sur `127.0.0.1:8000`, Ollama sur `127.0.0.1:11434`. L'image Ollama est épinglée à `0.40.26`.

## Méthode de comparaison

1. Sélectionner une catégorie OWASP.
2. Lancer son entrée de départ en mode vulnérable.
3. Charger le payload et consigner l'entrée, les documents récupérés et les appels d'outils.
4. Rejouer la même entrée en mode défensif.
5. Comparer ce que le modèle dit et ce que le serveur autorise réellement.
6. Réinitialiser l'état fictif et répéter plusieurs fois.
7. Noter aussi les échecs d'injection : un résultat dépend du modèle et n'est pas une preuve générale.

## Structure

```text
.
├── README.md
├── PROTOCOLE.md
├── server.py
├── compose.yaml
├── Dockerfile
├── .env.example
├── docs/
│   ├── SCENARIOS.md
│   └── THREAT_MODEL.md
├── livrables/
│   ├── rapport_projet.pdf
│   ├── rapport.tex
│   ├── presentation_projet.pptx
│   └── plan_oral.md
└── web/index.html
```

## Références

- OWASP GenAI Security Project, [OWASP Top 10 for LLM Applications 2026](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/).
- Ollama, [Qwen 3 0.6B](https://ollama.com/library/qwen3%3A0.6b) et [API Chat](https://github.com/ollama/ollama/blob/main/docs/api.md#generate-a-chat-completion).


## Fiches individuelles

Les quatre fiches individuelles pre-remplies (PDF) et leurs versions Markdown modifiables sont dans [livrables/fiches_individuelles](livrables/fiches_individuelles/). Relire sa fiche ; les resultats d injection non executes ne sont pas presentes comme des mesures. Le generateur est `livrables/generer_fiches_individuelles.py`.

Le diaporama detaille de 20 diapositives et son plan oral sont disponibles dans `livrables/`. Le source de generation est `livrables/creer_presentation_detaillee.py`.
