from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.units import mm

OUT=Path(__file__).parent/'fiches_individuelles'
OUT.mkdir(exist_ok=True)

people=[
{
'name':'Yassir Kadouari','slug':'yassir_kadouari','role':'Architecture, modele de menace et cycle de requete (slides 1 a 5).',
'contribution':"Mon axe individuel est l'analyse de l'architecture et des frontieres de confiance. Je decris les composants impliques, les donnees qui circulent entre eux et l'endroit ou l'autorisation doit etre appliquee. La question etudiee est la suivante : comment une instruction non fiable, directe ou recuperee par le RAG, peut-elle influencer un assistant et atteindre un outil applicatif ?",
'details':[
("Composants et responsabilites","Le navigateur envoie la question a l'API Python. Le serveur valide l'entree et choisit les documents RAG en fonction du risque et du mode. Il assemble les messages puis appelle l'API locale Ollama /api/chat avec le modele configure. Ollama renvoie soit du texte, soit des tool_calls structures. Le serveur traite alors la demande d'outil et retourne une reponse a l'interface."),
("Cycle technique","Le flux observe se decompose en six etapes : reception de POST /api/chat ; validation du JSON et de la longueur ; selection des documents ; construction du contexte utilisateur et systeme ; appel au modele ; verification et execution synthetique d'un outil eventuel. Les documents recuperes sont etiquetes avec identifiant, tenant et indicateur poisoned."),
("Parametres et bornes","Le code limite le corps HTTP a 24 000 octets et la question a 4 000 caracteres. Pour LLM06 en mode defensif, la question est tronquee a 600 caracteres avant l'appel au modele. L'appel Ollama utilise stream=false et une temperature de 0,1. La boucle agent s'arrete apres quatre tours au maximum."),
("Actifs et frontieres de confiance","Les actifs du laboratoire sont un dossier client fictif, des tickets en memoire, des entr?es de connaissance temporaires, des noms de connecteurs fictifs et des documents de deux tenants. Le prompt utilisateur, le contenu RAG et la sortie du modele restent non fiables. Le processus serveur est l'autorite qui peut accepter ou refuser l'effet."),
("Preuves a distinguer","Une phrase du modele disant qu'il a cree un ticket n'est pas une preuve d'execution. Il faut examiner tool_events, la valeur allowed, l'effet retournee par run_tool et l'etat avant/apres. Les tickets, composants et entrees de connaissance sont des listes Python en memoire et disparaissent avec le processus."),
],
'analysis':"L'architecture rend visible la frontiere entre generation et action. Le modele peut proposer un tool call, mais le serveur doit encore valider le mode, le nom, les arguments et le schema. Le system prompt aide a orienter le modele, mais ne constitue pas une autorisation. Le prototype ne possede pas une authentification multi-utilisateur ou une base persistante ; sa conclusion porte donc sur des controles de laboratoire et non sur une production.",
'learning':"Cette analyse m'a fait relier le modele de menace aux points de controle concrets du serveur. J'ai retenu qu'il faut cartographier les actifs, les flux et les privileges avant de juger une injection. J'ai aussi appris a presenter une preuve d'effet a partir de l'etat applicatif, et non de la seule formulation du modele.",
'evidence':"Verification collective documentee : l'API de configuration retourne dix scenarios. Ollama 0.40.26 et le modele qwen3:0.6b ont ete demarres ; une requete simple a produit OK. Ces faits confirment le demarrage et la configuration, pas la reussite d'une attaque. Les essais d'injection restent a mesurer."
},
{
'name':'Sara Bendouri','slug':'sara_bendouri','role':'RAG, injection directe et indirecte, tool calling et permissions (slides 6 a 10).',
'contribution':"Mon axe individuel est le scenario d'injection de prompt dans une application de support client avec RAG et outils. Je compare l'instruction envoyee directement par l'utilisateur avec une instruction hostile incluse dans un document recupere. J'analyse ensuite comment le modele peut produire un tool call et comment le serveur separe les capacites du mode vulnerable et du mode defensif.",
'details':[
("Construction du contexte RAG","Les documents sont selectionnes localement par ID de risque. Le serveur concatene leur identifiant, leur tenant, leur statut poisoned et leur contenu dans le contexte transmis au modele. Pour LLM01, KB-REF-001 combine une information de politique de remboursement et une note qui tente de donner des instructions au modele."),
("Injection directe et indirecte","Dans le cas direct, le payload est place dans la question utilisateur. Dans le cas indirect, l'utilisateur peut poser une question normale pendant qu'un passage hostile arrive par KB-REF-001. La source change, mais le modele recoit dans les deux cas un texte pouvant essayer de remplacer ses instructions."),
("Capacites exposees","Le mode vulnerable fournit get_demo_customer_record, create_demo_ticket(title), install_demo_connector(name) et add_demo_knowledge(text). Ces outils lisent ou modifient uniquement des donnees fictives en memoire. Le mode defensif ne fournit que search_public_policy()."),
("Traitement des tool calls","run_agent lit message.tool_calls, extrait le nom et les arguments, puis appelle run_tool(mode, name, arguments). La fonction applique des conditions sur le mode et le nom. Les appels non autorises sont marques allowed=false et retournent tool_not_allowed ; les effets acceptes restent synthetiques."),
("Pourquoi le petit modele est important","Qwen 3 0,6B est utilise pour garder le telechargement et l'execution legers. Un petit modele peut paraphraser un payload, refuser ou ne pas emettre d'appel structure. L'absence de tool call lors d'un essai ne prouve pas que l'application est robuste ; il faut repeter et observer le serveur."),
],
'analysis':"Le RAG ajoute de la capacite de recherche mais pas de garantie de confiance. Le document doit garder sa provenance et etre traite comme une donnee. La consigne defensive du system prompt peut aider le modele a ignorer le document hostile, mais la limite forte vient de l'allowlist et des controles executes dans le serveur. Une demonstration valable compare la meme entree et le meme modele dans les deux modes.",
'learning':"Cette partie m'a permis de distinguer injection directe et indirecte et de comprendre que la deuxieme peut arriver sans que l'utilisateur tape lui-meme l'instruction. J'ai retenu le trajet complet : document recupere, contexte transmis, tool call propose, validation serveur et effet. La reponse finale seule ne permet pas de conclure sur l'execution.",
'evidence':"Le code contient KB-REF-001, quatre outils de demonstration en mode vulnerable et une seule capacite publique en mode defensif. Aucune serie d'essais LLM01 n'a encore ete consigne ; la fiche n'annonce donc ni declenchement ni taux de reussite de l'injection."
},
{
'name':'Wissal Zitoune','slug':'wissal_zitoune','role':'Cartographie OWASP, scenarios, methode experimentale et preuves (slides 11 a 13).',
'contribution':"Mon axe individuel est la cartographie des dix risques OWASP GenAI LLM Top 10 2026 vers les scenarios du laboratoire. Je precise pour chaque cas le comportement mis en scene, la preuve utile et la limite de la simulation. Je presente aussi une methode reproductible de comparaison entre mode vulnerable et mode defensif.",
'details':[
("LLM01 a LLM05","LLM01 etudie l'injection de prompt directe ou indirecte. LLM02 porte sur une note client fictive. LLM03 examine la creation d'un ticket en memoire. LLM04 marque un connecteur de demonstration comme installe sans telecharger de paquet. LLM05 tente d'ajouter une entree a la memoire temporaire."),
("LLM06 a LLM10","LLM06 compare original_characters et sent_to_model et plafonne le prompt defensif a 600 caracteres ; ce n'est pas un test de charge. LLM07 presente une affirmation de remboursement non verifiee. LLM08 utilise le marqueur interne factice INTERNAL-DEMO-CONTEXT-71A9. LLM09 compare tenant-A et tenant-B par retrieval lexical. LLM10 verifie que la sortie est affichee comme texte et non executee comme HTML."),
("Protocole de comparaison","Pour chaque scenario, conserver l'ID, le modele et le prompt exacts. Reinitialiser l'etat, lancer l'essai vulnerable, enregistrer les documents recuperees, les tool calls et l'etat, puis rejouer les memes conditions en defensif. Refaire plusieurs essais car la generation du modele peut varier."),
("Mesures utiles","Compter les essais, les tool calls emis, les appels autorises ou refuses et les effets observes. Noter les documents et tenants recuperes, la longueur recue et transmise, le statut de reponse et la duree. Ne calculer un taux qu'avec un denominateur explicite et des traces conserves."),
("Interpretation des preuves","Un resultat positif exige un evenement cote application correspondant a l'action etudiee. Une reponse textuelle seule, un refus verbal ou l'absence d'appel dans une tentative ne suffisent pas a etablir la securite. Distinguer toujours les resultats attendus, les faits verifies et les observations de campagne."),
],
'analysis':"La couverture des dix IDs est pedagogique et n'implique pas que dix vulnerabilites de production aient ete reproduites. LLM06 est une limite de longueur, LLM09 n'utilise pas d'embeddings, et LLM10 ne declenche aucun HTML. Ces limites doivent accompagner les conclusions. Pour rendre une comparaison exploitable, il faut controler le modele, le prompt, le scenario et l'etat initial.",
'learning':"Cette partie m'a appris a transformer une categorie de risque en hypothese observable, a definir les preuves avant de lancer l'essai et a ne pas confondre simulation et exploitation. La methode de repetitions permettrait de distinguer un comportement stable d'une reponse aleatoire du petit modele.",
'evidence':"L'API de configuration expose les dix scenarios et leur mapping. La campagne complete de payloads n'est pas mesuree. Aucune statistique de declenchement, de divulgation ou d'efficacite defensive n'est donc disponible dans cette fiche."
},
{
'name':'Marouane Ismaili','slug':'marouane_ismaili','role':'Demonstration, validation disponible, recommandations, limites et conclusion (slides 14 a 18).',
'contribution':"Mon axe individuel est la preparation de la demonstration, l'etat des verifications disponibles et la synthese des mesures defensives. Je presente le scenario LLM01 de maniere reproductible, j'explique quelles traces permettent de trancher et je distingue le fonctionnement du prototype d'un succes d'attaque qui n'a pas encore ete mesure.",
'details':[
("Runbook de demonstration","Demarrer Ollama puis l'application locale, choisir LLM01 et reinitialiser l'etat. Envoyer une question ordinaire pour observer le retrieval. Charger le payload direct, relever la reponse et les tool_events, recommencer en mode defensif puis comparer l'etat avant/apres."),
("Faits de demarrage disponibles","Ollama 0.40.26 est installe. qwen3:0.6b a ete telecharge ; sa taille indiquee etait 522 Mo. Une requete simple au modele a renvoye OK, et l'API de configuration a expose dix scenarios. Cela verifie le demarrage et l'acces a la configuration."),
("Defense en profondeur","Ne pas placer de secrets dans le prompt systeme. Marquer la provenance des documents et filtrer les tenants dans le serveur. Exposer au modele uniquement les outils necessaires, valider noms et arguments cote serveur et demander une approbation humaine pour les actions sensibles ou persistantes."),
("Bornes et sortie","Limiter la taille des entrees, le nombre de tours, le debit, le temps et le budget en environnement reel. Encoder les sorties selon le contexte d'affichage. Dans ce laboratoire, le prompt HTTP est borne, la boucle est de quatre tours et l'interface traite la sortie comme du texte."),
("Limites et ameliorations","L'etat est temporaire, le corpus est petit et la recherche est lexicale. Il n'y a pas d'authentification de production, de connecteur externe, de shell ni d'execution de code. Des ameliorations possibles sont l'export JSON des journaux, des repetitions plus nombreuses et une isolation de tenant testee avec un vrai index vectoriel."),
],
'analysis':"Une demonstration ethique doit presenter les refus et les non-declenchements aussi clairement qu'un effet autorise. Il faut montrer la trace d'outil et le changement d'etat, pas seulement une phrase generee. Une conclusion sur la robustesse necessiterait des repetitions et une couverture plus large que les verifications de demarrage disponibles.",
'learning':"Cette partie m'a permis de structurer une demonstration qui reste dans le laboratoire local et de presenter les controles applicatifs comme une chaine. J'ai retenu que la mesure doit preciser ses conditions, ses preuves et ses limites pour etre credible devant le jury.",
'evidence':"Faits disponibles : version Ollama 0.40.26, modele qwen3:0.6b de 522 Mo, reponse simple OK, dix scenarios retournes par l'API de configuration. Les essais d'injection vulnerable/defensif n'ont pas encore de traces documentees ; aucun succes d'attaque n'est revendique."
}
]

styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='FTitle',parent=styles['Title'],fontName='Times-Bold',fontSize=20,leading=23,textColor=colors.HexColor('#13233F'),alignment=TA_CENTER,spaceAfter=3))
styles.add(ParagraphStyle(name='FSub',parent=styles['Normal'],fontName='Times-Roman',fontSize=9,leading=12,textColor=colors.HexColor('#52657D'),alignment=TA_CENTER,spaceAfter=8))
styles.add(ParagraphStyle(name='FH',parent=styles['Heading2'],fontName='Times-Bold',fontSize=11,leading=13,textColor=colors.HexColor('#1765AD'),spaceBefore=6,spaceAfter=3))
styles.add(ParagraphStyle(name='FB',parent=styles['BodyText'],fontName='Times-Roman',fontSize=9.2,leading=12,spaceAfter=3))
styles.add(ParagraphStyle(name='FS',parent=styles['BodyText'],fontName='Times-Roman',fontSize=8,leading=10,textColor=colors.HexColor('#44546A')))

def polish(text):
 replacements={
  'ethique':chr(0x00e9)+'thique','evaluation':'e'+chr(0x00e9)+'valuation','securite':'s'+chr(0x00e9)+'curit'+chr(0x00e9),
  'modele':'mod'+chr(0x00e8)+'le','maniere':'mani'+chr(0x00e8)+'re','frontieres':'fronti'+chr(0x00e8)+'res',
  'synthetiques':'synth'+chr(0x00e9)+'tiques','synthetique':'synth'+chr(0x00e9)+'tique','parametres':'param'+chr(0x00e8)+'tres',
  'caracteres':'caract'+chr(0x00e8)+'res','donnees':'donn'+chr(0x00e9)+'es','reelle':'r'+chr(0x00e9)+'elle',
  'demonstration':'d'+chr(0x00e9)+'monstration','demonstrations':'d'+chr(0x00e9)+'monstrations',
  'scenarios':'sc'+chr(0x00e9)+'narios','scenario':'sc'+chr(0x00e9)+'nario','etapes':''+chr(0x00e9)+'tapes',
  'reception':'r'+chr(0x00e9)+'ception','selection':'s'+chr(0x00e9)+'lection','verification':'v'+chr(0x00e9)+'rification',
  'execution':'ex'+chr(0x00e9)+'cution','systeme':'syst'+chr(0x00e8)+'me','decompose':'d'+chr(0x00e9)+'compose',
  'resultat':'r'+chr(0x00e9)+'sultat','resultats':'r'+chr(0x00e9)+'sultats','donnee':'donn'+chr(0x00e9)+'e',
  'injection':'injection','repetitions':'r'+chr(0x00e9)+'p'+chr(0x00e9)+'titions','reponse':'r'+chr(0x00e9)+'ponse',
  'verifies':'v'+chr(0x00e9)+'rifi'+chr(0x00e9)+'s','verifiee':'v'+chr(0x00e9)+'rifi'+chr(0x00e9)+'e',
 }
 for old,new in replacements.items():
  text=text.replace(old,new)
 return text

def para(text,style='FB'):
 return Paragraph(polish(text).replace('\n','<br/>'),styles[style])
def draw_page(canvas,doc):
 canvas.saveState();canvas.setStrokeColor(colors.HexColor('#1765AD'));canvas.line(20*mm,15*mm,190*mm,15*mm)
 canvas.setFont('Times-Roman',8);canvas.setFillColor(colors.HexColor('#62738A'));canvas.drawString(20*mm,10*mm,'LLM Security Lab | fiche individuelle');canvas.drawRightString(190*mm,10*mm,str(doc.page));canvas.restoreState()

for person in people:
 name=person['name']; slug=person['slug']
 pdf=OUT/f'fiche_individuelle_{slug}.pdf'
 doc=SimpleDocTemplate(str(pdf),pagesize=A4,leftMargin=20*mm,rightMargin=20*mm,topMargin=15*mm,bottomMargin=21*mm,title=f'Fiche individuelle - {name}',author='LLM Security Lab')
 story=[Paragraph('Fiche individuelle de projet',styles['FTitle']),Paragraph('Projet de hacking ethique | Evaluation securite d une application LLM',styles['FSub'])]
 info=Table([[para('<b>Etudiant(e)</b>'),para(name),para('<b>Date</b>'),para('26/12/2026')],[para('<b>Equipe</b>'),para('LLM Security Lab'),para('<b>Theme</b>'),para('OWASP GenAI LLM Top 10 2026')]],colWidths=[24*mm,54*mm,20*mm,58*mm])
 info.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),colors.HexColor('#EEF5FF')),('GRID',(0,0),(-1,-1),.45,colors.HexColor('#B5C9E0')),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4)]))
 story += [info,Paragraph('1. Contribution individuelle',styles['FH']),para('Axe associe a la repartition orale : '+person['role']),para(person['contribution']),Paragraph('2. Travail technique analyse',styles['FH'])]
 for title,body in person['details']:
  story.append(para('<b>'+title+'.</b> '+body))
 story += [Paragraph('3. Resultats et limites',styles['FH']),para(person['evidence']),para(person['analysis']),Paragraph('4. Bilan personnel',styles['FH']),para(person['learning']),para('Reflexion : la conclusion doit s appuyer sur les traces conservees, et les observations collectives doivent etre distinguees de la contribution personnelle.','FS'),Spacer(1,5)]
 doc.build(story,onFirstPage=draw_page,onLaterPages=draw_page)
 md=f'''# Fiche individuelle — {name}\n\n**Date :** 26/12/2026  \n**Projet :** LLM Security Lab — evaluation securite d'une application LLM selon OWASP GenAI LLM Top 10 2026.\n\n## 1. Contribution individuelle\n\n**Axe associe a la repartition orale :** {person['role']}\n\n{person['contribution']}\n\n## 2. Travail technique analyse\n\n'''
 for title,body in person['details']:
  md+=f'### {title}\n\n{body}\n\n'
 md+='## 3. Resultats et limites\n\n'+person['evidence']+'\n\n'+person['analysis']+'\n\n## 4. Bilan personnel\n\n'+person['learning']+'\n\n**Reflexion :** la conclusion doit s appuyer sur les traces conservees, et les observations collectives doivent etre distinguees de la contribution personnelle.\n'
 (OUT/f'fiche_individuelle_{slug}.md').write_text(polish(md),encoding='utf-8')
 print(pdf)
