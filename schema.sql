CREATE TABLE IF NOT EXISTS entreprises (
    id SERIAL PRIMARY KEY,
    code_entreprise VARCHAR(30) UNIQUE NOT NULL,
    nom_entreprise VARCHAR(200),
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    statut VARCHAR(30) DEFAULT 'EN_COURS',
    parcours VARCHAR(20),
    est_admissible BOOLEAN DEFAULT NULL
);

CREATE TABLE IF NOT EXISTS repondants (
    id SERIAL PRIMARY KEY,
    entreprise_id INTEGER REFERENCES entreprises(id),
    phone_whatsapp VARCHAR(20) NOT NULL UNIQUE,
    current_state VARCHAR(30) DEFAULT 'S0',
    fonction_repondant VARCHAR(100),
    date_debut TIMESTAMP DEFAULT NOW(),
    date_fin TIMESTAMP,
    last_message_at TIMESTAMP DEFAULT NOW(),
    canal_recontact VARCHAR(20),
    horaire_prefere VARCHAR(100)
);

CREATE TABLE IF NOT EXISTS reponses (
    id SERIAL PRIMARY KEY,
    entreprise_id INTEGER REFERENCES entreprises(id),
    repondant_id INTEGER REFERENCES repondants(id),
    question_code VARCHAR(20) NOT NULL,
    question_label TEXT,
    reponse_valeur TEXT NOT NULL,
    reponse_libre TEXT,
    created_at TIMESTAMP DEFAULT NOW(),
    UNIQUE(entreprise_id, repondant_id, question_code)
);

CREATE TABLE IF NOT EXISTS logs_webhook (
    id SERIAL PRIMARY KEY,
    phone VARCHAR(20),
    payload JSONB,
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_reponses_question ON reponses(question_code, reponse_valeur);
CREATE INDEX IF NOT EXISTS idx_entreprises_statut ON entreprises(statut);
