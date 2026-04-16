import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# Définition des choix pour chaque colonne
choix = {
    'age': list(range(18, 66)),
    'sexe': ['Masculin', 'Féminin'],
    'situation_familiale': ['Célibataire', 'Marié(e)', 'Divorcé(e)', 'Veuf(ve)', 'En couple'],
    'nb_enfants': [0, 1, 2, 3, 4, 5, 6],
    'nationalite': ['Française', 'Belge', 'Suisse', 'Canadienne', 'Marocaine', 'Sénégalaise', 'Algérienne', 'Tunisienne'],
    'niveau_education': ['Sans diplôme', 'Diplôme secondaire', 'Bac', 'Bac+2', 'Licence', 'Master', 'Doctorat'],
    'specialisation': [
        'Informatique et technologies numériques', 'Sciences économiques et gestion', 
        'Langues étrangères appliquées', 'Sciences de l\'éducation', 'Droit et sciences politiques',
        'Psychologie et sciences cognitives', 'Biologie et sciences environnementales',
        'Ingénierie et sciences appliquées', 'Arts et design'
    ],
    'annee_diplome': list(range(1980, 2025)),
    'formation_continue_5ans': ['Oui', 'Non'],
    'statut_emploi': ['Salarié(e)', 'Indépendant(e)', 'Chef d\'entreprise', 'Étudiant(e)', 'Sans emploi'],
    'secteur_activite': [
        'Industrie', 'Services', 'Éducation', 'Santé', 'Administration publique',
        'Technologie', 'Finance', 'Commerce'
    ],
    'type_contrat': ['CDI', 'CDD', 'Temps partiel', 'Temps plein', 'Travail intérimaire', 'Freelance'],
    'poste': [
        'Chef de projet', 'Développeur logiciel', 'Data Scientist', 'Responsable marketing',
        'Analyste financier', 'Assistant administratif', 'Chargé de communication',
        'Technicien support IT', 'Directeur commercial', 'Ingénieur process'
    ],
    'annees_experience': list(range(0, 41)),
    'annees_poste_actuel': list(range(0, 21)),
    'taille_entreprise': ['TPE (moins de 10 employés)', 'PME (10-250 employés)', 'Grande entreprise (plus de 250 employés)'],
    'niveau_hierarchique': ['Collaborateur', 'Manager intermédiaire', 'Direction/Cadre supérieur', 'Dirigeant'],
    'revenu_mensuel': list(range(1500, 10001, 100)),
    'sources_revenu': ['Salaire', 'Revenus locatifs', 'Dividendes', 'Aides sociales'],
    'ville': [
        'Paris', 'Lyon', 'Marseille', 'Bordeaux', 'Toulouse', 
        'Lille', 'Nice', 'Nantes', 'Strasbourg', 'Montpellier', 'Reims'
    ],
    'region': [
        'Île-de-France', 'Auvergne-Rhône-Alpes', 'Provence-Alpes-Côte d\'Azur',
        'Nouvelle-Aquitaine', 'Occitanie', 'Hauts-de-France', 'Grand Est',
        'Pays de la Loire', 'Bretagne', 'Normandie'
    ],
    'type_residence': ['Zone urbaine', 'Zone rurale', 'Banlieue'],
    'propriete_logement': ['Propriétaire', 'Locataire', 'Logé à titre gratuit'],
    'transport_principal': ['Voiture personnelle', 'Transport en commun', 'Vélo', 'À pied'],
    'temps_trajet': list(range(5, 121, 5)),
    'niveau_numerique': ['Débutant', 'Intermédiaire', 'Avancé', 'Expert'],
    'equipements': [
        'Ordinateur fixe', 'Ordinateur portable', 'Tablette', 'Smartphone'
    ],
    'connexion_internet': ['Fibre', 'ADSL', '4G-5G', 'Satellite', 'Aucune'],
    'motivation_principale': [
        'Développer des compétences professionnelles', 'Intérêt personnel',
        'Obligation professionnelle', 'Avancement de carrière', 'Reconversion professionnelle'
    ],
    'objectifs_formation': [
        'Obtenir une certification', 'Améliorer des compétences spécifiques',
        'Réorienter ma carrière', 'Satisfaire ma curiosité intellectuelle',
        'Résoudre des problèmes professionnels spécifiques'
    ],
    'importance_connaissance': ['Pas important', 'Assez important', 'Important', 'Très important'],
    'attentes_formation': [
        'Approfondir mes connaissances en IA', 'Obtenir une certification reconnue',
        'Résoudre des problèmes spécifiques', 'Gagner en compétitivité sur le marché du travail',
        'Comprendre les bases de l\'intelligence artificielle', 'Développer des projets concrets'
    ],
    'temps_etude_hebdo': ['Moins de 5 heures', '5-10 heures', '10-20 heures', 'Plus de 20 heures'],
    'preference_etude': ['Seul(e)', 'En groupe', 'Les deux'],
    'moment_productif': ['Matin', 'Après-midi', 'Soir', 'Nuit'],
    'outils_etude': [
        'Manuels et livres', 'Vidéos en ligne', 'Forums de discussion',
        'Applications mobiles', 'Cours en ligne (MOOC)', 'Podcasts'
    ],
    'organisation_etude': [
        'Calendrier détaillé et planification', 'Études intensives à la dernière minute',
        'Études régulières sans planification détaillée'
    ],
    'materiel_pedagogique_pref': ['Vidéos', 'Textes', 'Exercices pratiques', 'Discussions et échanges'],
    'reception_info_pref': [
        'Par écrit', 'Oralement', 'Par des démonstrations pratiques', 'Par des exercices interactifs'
    ],
    'style_apprentissage': [
        'Visuel', 'Auditif', 'Lecture/Écriture', 'Kinesthésique'
    ],
    'preference_apprentissage': [
        'En suivant une progression linéaire et structurée', 'En explorant librement selon vos intérêts',
        'Par la résolution de problèmes concrets', 'Par l\'observation et l\'imitation'
    ],
    'vitesse_apprentissage': [
        'Lentement mais sûrement', 'À un rythme modéré', 'Rapidement', 'Variable selon les sujets'
    ],
    'difficulte_parcours': ['Très facile', 'Assez facile', 'Difficile', 'Très difficile'],
    'difficultes_principales': [
        'Charge de travail excessive', 'Complexité des sujets', 'Accès aux ressources',
        'Manque de temps', 'Motivation'
    ],
    'aspect_aide_progression': [
        'Support des formateurs', 'Contenu bien structuré', 'Exercices pratiques réguliers',
        'Feedback rapide et constructif', 'Apprentissage collaboratif en groupe',
        'Disponibilité des ressources', 'Flexibilité des horaires', 'Approche pédagogique interactive'
    ],
    'aspect_frustration': [
        'Charge de travail excessive', 'Manque de soutien', 'Contenus peu clairs',
        'Rythme trop rapide', 'Évaluations mal adaptées', 'Manque d\'interaction',
        'Ressources limitées', 'Objectifs peu précis', 'Aucun'
    ],
    'preparation_evaluation': [
        'Révision régulière tout au long du cours', 'Études intensives juste avant l\'évaluation',
        'Formation de groupe d\'étude', 'Utilisation de techniques de mémorisation spécifiques'
    ],
    'gestion_stress': [
        'Techniques de relaxation/méditation', 'Organisation et planification',
        'Répétition et sur-préparation', 'Je n\'éprouve pas de stress particulier',
        'Je ne gère pas bien ce stress'
    ],
    'importance_notes': ['Pas important', 'Assez important', 'Important', 'Très important'],
    'type_evaluation_pref': [
        'À choix multiples', 'À réponses courtes', 'Dissertation ou développement',
        'Projets pratiques', 'Présentations orales'
    ],
    'utilite_competences': ['Pas utile du tout', 'Assez utile', 'Utile', 'Très utile'],
    'equilibre_theorie_pratique': ['Trop théorique', 'Trop pratique', 'Bon équilibre'],
    'satisfaction_interaction': [
        'Très insatisfaisante', 'Insatisfaisante', 'Satisfaisante', 'Très satisfaisante'
    ],
    'niveau_engagement': ['Très faible', 'Faible', 'Élevé', 'Très élevé'],
    'reponse_attentes': ['Pas du tout', 'Partiellement', 'Largement', 'Complètement'],
    'barrieres_reussite': [
        'Manque de temps', 'Problèmes personnels', 'Difficulté des matières',
        'Problèmes de motivation', 'Contraintes professionnelles', 'Problèmes techniques'
    ],
    'envisage_abandon': ['Oui', 'Non'],
    'progression_satisfaction': [
        'Pas du tout satisfait', 'Assez satisfait', 'Satisfait', 'Très satisfait'
    ],
    'competences_acquises': [
        'Compréhension théorique du sujet', 'Applications pratiques',
        'Résolution de problèmes', 'Analyse critique', 'Communication et travail d\'équipe'
    ],
    'aspects_ameliorer': [
        'Clarté des explications', 'Support de cours', 'Interaction avec enseignants',
        'Équilibre théorie/pratique', 'Charge de travail', 'Disponibilité des ressources',
        'Feedback sur évaluations', 'Flexibilité des horaires', 'Aucun'
    ],
    'continuer_formation': ['Oui', 'Non', 'Incertain'],
    'application_competences': [
        'Optimiser mes processus professionnels', 'Améliorer ma productivité quotidienne',
        'Prendre des décisions éclairées', 'Résoudre des problèmes complexes',
        'Mieux communiquer en équipe', 'Développer de nouveaux projets',
        'Automatiser des tâches récurrentes', 'Gérer efficacement mon temps'
    ],
    'recommandation': ['Oui', 'Non'],
    'cours_inscrits': [
        'Machine learning appliqué', 'Statistiques pour la data',
        'Visualisation des données interactives', 'Introduction à l\'IA',
        'Big Data et Hadoop', 'Gestion de bases de données',
        'Data science pour débutants', 'Analyse prédictive et modélisation',
        'Python pour la data', 'Deep learning et réseaux neuronaux', 'SQL pour data science'
    ],
    'niveau_connaissances_prealable': ['Débutant', 'Intermédiaire', 'Avancé', 'Expert'],
    'interets_specifiques': [
        'Algorithmes avancés', 'Applications métier de l\'IA', 'Éthique de l\'IA',
        'Traitement du langage naturel', 'Computer vision', 'Systèmes de recommandation',
        'IA générative', 'Analyse prédictive', 'Machine learning avec Python',
        'Automatisation des processus'
    ],
    'format_contenu_pref': [
        'Vidéos courtes (5-15 min)', 'Vidéos longues (15+ min)', 'Articles et textes',
        'Études de cas', 'Exercices pratiques', 'Webinaires interactifs'
    ],
    'duree_ideale_formation': [
        'Moins de 10 heures', '10-20 heures', '20-50 heures', 'Plus de 50 heures'
    ],
    'importance_ia_personnalisee': [
        'Pas important', 'Peu important', 'Important', 'Très important'
    ],
    'confort_systeme_adaptatif': [
        'Très à l\'aise', 'Plutôt à l\'aise', 'Plutôt mal à l\'aise', 'Pas du tout à l\'aise'
    ]
}

# Fonction pour générer des valeurs cohérentes
def generer_valeur_coherente(ligne, colonne):
    # Certaines cohérences métier
    if colonne == 'annees_poste_actuel':
        return min(ligne['annees_experience'], random.choice(range(1, 11)))
    elif colonne == 'niveau_hierarchique':
        if ligne['annees_experience'] < 3:
            return random.choice(['Collaborateur'])
        elif ligne['annees_experience'] < 7:
            return random.choice(['Collaborateur', 'Manager intermédiaire'])
        elif ligne['annees_experience'] < 15:
            return random.choice(['Manager intermédiaire', 'Direction/Cadre supérieur'])
        else:
            return random.choice(['Manager intermédiaire', 'Direction/Cadre supérieur', 'Dirigeant'])
    elif colonne == 'revenu_mensuel':
        base = 1500
        if ligne['niveau_education'] == 'Doctorat':
            base += 1500
        elif ligne['niveau_education'] == 'Master':
            base += 1000
        elif ligne['niveau_education'] == 'Licence':
            base += 500
        
        if ligne['niveau_hierarchique'] == 'Dirigeant':
            base += 3000
        elif ligne['niveau_hierarchique'] == 'Direction/Cadre supérieur':
            base += 2000
        elif ligne['niveau_hierarchique'] == 'Manager intermédiaire':
            base += 1000
            
        # Ajouter une variation aléatoire
        return base + random.randint(-500, 500)
    elif colonne == 'difficultes_principales':
        # Combiner 1 ou 2 difficultés
        options = random.sample(choix[colonne], random.randint(1, 2))
        return ", ".join(options)
    elif colonne == 'equipements':
        # Combiner 1 à 4 équipements
        options = random.sample(choix[colonne], random.randint(1, 4))
        return ", ".join(options)
    elif colonne == 'competences_acquises' or colonne == 'aspects_ameliorer' or colonne == 'barrieres_reussite':
        # Combiner 1 ou 2 options
        options = random.sample(choix[colonne], random.randint(1, 2))
        return ", ".join(options)
    elif colonne == 'outils_etude':
        # Combiner 1 à 3 options
        options = random.sample(choix[colonne], random.randint(1, 3))
        return ", ".join(options)
    else:
        # Pour les autres colonnes, valeur aléatoire simple
        return random.choice(choix.get(colonne, ['N/A']))

# Génération du DataFrame
def generer_dataframe(nombre_lignes=100):
    data = []
    colonnes = list(choix.keys())
    
    for i in range(1, nombre_lignes + 1):
        ligne = {'id': i}
        
        # D'abord l'âge car d'autres valeurs en dépendent
        ligne['age'] = random.choice(choix['age'])
        
        # Ensuite le niveau d'éducation et l'expérience
        ligne['niveau_education'] = random.choice(choix['niveau_education'])
        
        # Années d'expérience cohérentes avec l'âge
        max_experience = ligne['age'] - 18  # Age moins l'âge minimum pour travailler
        ligne['annees_experience'] = min(random.randint(0, max_experience), 40)
        
        # Générer les autres valeurs en fonction des précédentes
        for colonne in colonnes:
            if colonne not in ligne:  # Si pas déjà défini
                ligne[colonne] = generer_valeur_coherente(ligne, colonne)
        
        data.append(ligne)
    
    return pd.DataFrame(data)

# Génération et exportation du DataFrame
df = generer_dataframe(100)
df.to_csv('eduinnov_survey_responses.csv', index=False, encoding='utf-8')

print(f"Fichier CSV généré avec succès: eduinnov_survey_responses.csv")
print(f"Nombre de réponses: {len(df)}")
print(f"Nombre de colonnes: {len(df.columns)}")
print("\nAperçu des données:")
print(df.head(3))