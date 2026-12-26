# Livrables

- `rapport_projet.pdf` : rapport detaille, avec les annexes de scenarios, configuration, preuves disponibles et procedure de demonstration.
- `rapport.tex` : source LaTeX du rapport.
- `presentation_projet.pptx` : diaporama technique de 18 diapositives pour 17 a 20 minutes.
- `plan_oral.md` : repartition detaillee pour les quatre membres.
- `fiches_individuelles/` : quatre fiches individuelles completes, une par membre, en PDF et en Markdown modifiable.
- `generer_fiches_individuelles.py` : source qui genere les quatre fiches.
- `generer_livrables.py` : source du rapport PDF et de la presentation.

Les fiches distinguent les responsabilites de presentation, l'analyse du prototype et les faits collectivement verifies. Elles n'inventent pas de resultats d'injection : les essais d'attaque restent a executer et a documenter. Chaque membre peut relire et corriger sa fiche avant soumission.

Pour regenerer les fiches :

```powershell
python livrables/generer_fiches_individuelles.py
```

Pour regenerer le rapport et les slides :

```powershell
python -m pip install -r livrables/requirements-livrables.txt
python livrables/generer_livrables.py
```
