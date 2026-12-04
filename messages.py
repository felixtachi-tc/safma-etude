# messages.py - Textes exacts du Questionnaire Etude Entreprise Distribution
# Règle WhatsApp: boutons max 3, liste max 10 lignes

MESSAGES = {
    "S0": {
        "text": "Bonjour.\nNous réalisons actuellement une étude sur les systèmes d'information utilisés par les entreprises de distribution afin de mieux comprendre comment les données relatives aux ventes, aux stocks, aux commandes, aux clients et aux performances commerciales sont collectées, suivies et exploitées dans les activités quotidiennes.\n\nCette étude vise à identifier les pratiques actuelles, les difficultés rencontrées ainsi que les besoins d'amélioration en matière de gestion et de pilotage de l'activité.\n\nLes réponses seront analysées de façon regroupée et resteront confidentielles. Votre participation est volontaire. Vous pouvez passer une question ou interrompre l'entretien à tout moment.\n\nIl ne s'agit pas d'une démarche commerciale ou de vente.\n\nAcceptez-vous de participer ?",
        "buttons": ["Oui", "Non"]
    },
    "END_REFUS": {"text": "Merci pour votre temps. Bonne journée. 🙏"},
    "END_HORS_CIBLE": {"text": "Merci pour votre temps. Cette étude concerne les entreprises de distribution ou de vente en gros. Bonne journée."},
    "END_NON_FACTURANT": {"text": "Merci pour votre temps. Cette étude concerne les entreprises qui établissent des factures pour leurs clients. Bonne journée."},
    "END_INCONNU_VERIFIER": {"text": "Merci. Nous allons vérifier auprès du responsable facturation / informatique concerné. Nous vous recontacterons si besoin. Merci pour votre temps."},
    "END_MERCI": {"text": "Merci pour votre participation."},

    # A. ADMISSIBILITE
    "Q1": {"text": "1. L'entreprise exerce-t-elle une activité de distribution ou de vente en gros ?", "buttons": ["Oui", "Non"]},
    "Q2": {
        "text": "2. L'entreprise établit-elle des factures pour ses clients, manuscrites, imprimées ou électroniques, pour certaines ventes ou sur demande ?\n\nUne facture est un document relatif à une vente remis au client. Un relevé interne, bon de livraison ou reçu seul ne suffit pas.",
        "list": ["Oui, manuscrites", "Oui, imprimées ou électroniques", "Oui, les deux formats", "Non"]
    },

    # B. PROFIL
    "Q3": {
        "text": "3. Quelle est votre fonction principale ?",
        "list": ["Direction / propriétaire", "Ventes / commercial", "Finance / comptabilité", "Opérations / stock / logistique", "Informatique / utilisateur facturation", "Autre"]
    },
    "Q3_AUTRE": {"text": "Précisez votre fonction :"},
    "Q4": {
        "text": "4. Quelle est l'activité dominante ?",
        "list": ["Distribution en gros", "Gros et détail", "Importation et distribution", "Autre"]
    },
    "Q4_AUTRE": {"text": "Précisez l'activité dominante :"},
    "Q5": {
        "text": "5. Combien de sites l'entreprise exploite-t-elle ?",
        "list": ["1", "2 à 3", "4 à 10", "Plus de 10", "Ne sait pas"]
    },

    # C. ROUTAGE
    "Q7": {
        "text": "7. L'entreprise utilise-t-elle actuellement un logiciel ou une application pour créer des factures ?",
        "list": ["Oui, sur l'ensemble", "Oui, sur certains sites", "Non, mais avant oui", "Non, jamais", "Ne sait pas"]
    },

    # PARCOURS U
    "U1": {"text": "U1. Quel est le nom de l'outil principal utilisé ?"},
    "U2": {
        "text": "U2. Quelle proportion des factures est produite avec cet outil ?",
        "list": ["Moins de 25 %", "25 à 49 %", "50 à 74 %", "75 à 99 %", "Toutes ou presque toutes", "Ne sait pas"]
    },
    "U3a": {
        "text": "U3. Quelles fonctions l'entreprise utilise-t-elle réellement ?\n\nEnvoyez la 1ère fonction :\n1. Factures et avoirs\n2. Stocks multi-sites\n3. Commandes et livraisons\n4. Clients et tarifs/remises\n5. Crédits et règlements\n6. Comptabilité et rapports\n7. Autre",
        "list": ["Factures et avoirs", "Stocks multi-sites", "Commandes et livraisons", "Clients et tarifs/remises", "Crédits et règlements", "Comptabilité et rapports", "Autre"]
    },
    "U3b": {
        "text": "Et une 2ème fonction ? Si aucune autre, choisissez Terminé.",
        "list": ["Factures et avoirs", "Stocks multi-sites", "Commandes et livraisons", "Clients et tarifs/remises", "Crédits et règlements", "Comptabilité et rapports", "Autre", "Terminé"]
    },
    "U3_AUTRE": {"text": "Précisez l'autre fonction utilisée :"},
    "U4": {
        "text": "U4. Quel est votre niveau de satisfaction globale ?",
        "list": ["1 Très insatisfait", "2 Insatisfait", "3 Ni satisfait ni insatisfait", "4 Satisfait", "5 Très satisfait", "Ne sait pas"]
    },
    "U5": {
        "text": "U5. Au cours des trois derniers mois, à quelle fréquence l'outil a-t-il perturbé ou retardé une opération ?",
        "list": ["Jamais", "Rarement", "Parfois", "Souvent", "Très souvent", "Ne sait pas"]
    },
    "U6": {
        "text": "U6. Quel est le principal problème rencontré ?",
        "list": ["Pannes ou lenteur", "Erreurs ou perte de données", "Stock ou tarifs incorrects", "Difficulté d'utilisation", "Impression / intégration", "Assistance insuffisante", "Coût", "Aucun", "Autre"]
    },
    "U6_AUTRE": {"text": "Précisez le principal problème :"},
    "U7": {"text": "U7. Quelle amélioration serait la plus utile ?"},

    # PARCOURS A
    "A1": {"text": "A1. Quel outil l'entreprise utilisait-elle, si vous le connaissez ?\nSi vous ne savez pas, tapez NE SAIS PAS."},
    "A2": {
        "text": "A2. Quelle est la raison principale de l'abandon ?",
        "list": ["Coût", "Manque de formation", "Outil trop complexe ou inadapté", "Pannes ou perte de données", "Manque d'assistance", "Internet, équipement ou électricité", "Autre"]
    },
    "A2_AUTRE": {"text": "Précisez la raison de l'abandon :"},
    "A3": {
        "text": "A3. L'entreprise envisagerait-elle de réutiliser ou d'adopter un autre outil dans les 12 prochains mois ?",
        "list": ["Oui, certainement", "Oui, probablement", "Probablement pas", "Certainement pas", "Ne sait pas"]
    },

    # PARCOURS N
    "N1": {
        "text": "N1. Quelle est la raison principale pour laquelle l'entreprise n'utilise pas de logiciel de facturation ?",
        "list": ["Coût", "Manque de formation ou de compétences", "Méthode papier jugée suffisante", "Outil adapté difficile à trouver", "Peur du changement ou de perte de données", "Internet, équipement ou électricité", "Manque de confiance / confidentialité", "Pas de budget ou de décision", "Autre"]
    },
    "N1_AUTRE": {"text": "Précisez la raison principale :"},
    "N2": {
        "text": "N2. Quel facteur pourrait le plus encourager l'entreprise à en adopter un ?",
        "list": ["Coût accessible", "Démonstration et période d'essai", "Formation et accompagnement", "Fonctionnement avec Internet limité", "Recommandation d'un partenaire/comptable", "Garantie de sécurité et sauvegarde des données", "Aucun facteur", "Autre"]
    },
    "N2_AUTRE": {"text": "Précisez le facteur :"},
    "N3": {
        "text": "N3. L'entreprise envisagerait-elle d'adopter un logiciel de facturation dans les 12 prochains mois ?",
        "list": ["Oui, certainement", "Oui, probablement", "Probablement pas", "Certainement pas", "Ne sait pas"]
    },

    # D. COMMUN
    "Q8a": {
        "text": "8. Quelles sont les deux difficultés opérationnelles les plus importantes ?\n\nEnvoyez la 1ère difficulté :",
        "list": ["Stocks inexacts, ruptures ou surstocks", "Suivi multi-dépôts et transferts", "Prix/remises et vente en gros/détail", "Commandes, préparation ou livraisons", "Retours, avoirs ou réclamations", "Crédits clients et impayés", "Caisse, paiements ou rapprochements", "Connaître les marges et la performance", "Lots, péremption ou traçabilité", "Internet, électricité ou équipements"]
    },
    "Q8a_AUTRE": {"text": "Précisez la 1ère difficulté :"},
    "Q8b": {
        "text": "Et la 2ème difficulté ? Si aucune autre, choisissez Aucune autre.",
        "list": ["Stocks inexacts, ruptures ou surstocks", "Suivi multi-dépôts et transferts", "Prix/remises et vente en gros/détail", "Commandes, préparation ou livraisons", "Retours, avoirs ou réclamations", "Crédits clients et impayés", "Caisse, paiements ou rapprochements", "Connaître les marges et la performance", "Lots, péremption ou traçabilité", "Internet, électricité ou équipements", "Aucune autre"]
    },
    "Q9": {
        "text": "9. À quelle fréquence ces difficultés entraînent-elles une perte d'argent, du temps ou des clients ?",
        "list": ["Jamais", "Rarement", "Parfois", "Souvent", "Très souvent", "Ne sait pas"]
    },
    "Q10": {
        "text": "10. Quelle fonction serait prioritaire pour l'entreprise ?",
        "list": ["Facturation", "Stock multi-sites", "Commandes et livraisons", "Tarifs/remises", "Crédits et recouvrement", "Comptabilité/rapports", "Fonctionnement avec Internet limité", "Autre"]
    },
    "Q10_AUTRE": {"text": "Précisez la fonction prioritaire :"},
    "Q11": {
        "text": "11. Quel accompagnement serait le plus utile ?",
        "list": ["Formation", "Installation et paramétrage", "Reprise des données", "Assistance continue", "Intégration comptable", "Démonstration / essai", "Aucun", "Autre"]
    },
    "Q11_AUTRE": {"text": "Précisez l'accompagnement le plus utile :"},

    # E. RECONTACT - UNIQUEMENT SI OUI
    "Q12": {
        "text": "12. Acceptez-vous d'être recontacté ?",
        "list": ["Oui, pour préciser les besoins", "Oui, aussi pour présentation solution", "Non"]
    },
    "E2_ENTREPRISE": {"text": "Nom de l'entreprise / nom commercial ?"},
    "E3_CONTACT": {"text": "Nom et fonction du contact ?"},
    "E4_TELEPHONE": {"text": "Téléphone professionnel / WhatsApp ?\nSi c'est ce numéro, tapez OUI."},
    "E5_EMAIL": {"text": "E-mail professionnel (facultatif) ?\nSi vous n'en avez pas, tapez NON."},
    "E6_CANAL": {
        "text": "Canal / horaire préféré ?\nChoisissez le canal, puis envoyez l'horaire, ex: Matin, Après-midi.",
        "list": ["Appel", "WhatsApp", "E-mail"]
    },
    "E6_HORAIRE": {"text": "Quel horaire préférez-vous pour être recontacté ?\nEx: Matin, Après-midi, Soir."},
}

# Questions qui demandent une précision si Autre
AUTRE_MAP = {
    "Q3": "Q3_AUTRE", "Q4": "Q4_AUTRE",
    "U3a": "U3_AUTRE", "U3b": "U3_AUTRE",
    "U6": "U6_AUTRE", "A2": "A2_AUTRE",
    "N1": "N1_AUTRE", "N2": "N2_AUTRE",
    "Q8a": "Q8a_AUTRE", "Q10": "Q10_AUTRE", "Q11": "Q11_AUTRE",
}