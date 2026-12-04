# db.py
import os, psycopg2, psycopg2.extras
from dotenv import load_dotenv
load_dotenv()

def get_conn():
    return psycopg2.connect(os.getenv("DATABASE_URL"), cursor_factory=psycopg2.extras.RealDictCursor)

def init_db():
    """Crée les tables si elles n'existent pas (idempotent)."""
    path = os.path.join(os.path.dirname(__file__), "schema.sql")
    conn = get_conn(); cur = conn.cursor()
    cur.execute(open(path, encoding="utf-8").read())
    conn.commit(); conn.close()

def get_or_create_prospect(phone):
    """Retourne (entreprise, repondant). Crée si nouveau. Code entreprise = ENT- + phone"""
    conn = get_conn(); cur = conn.cursor()
    cur.execute("SELECT * FROM repondants WHERE phone_whatsapp=%s", (phone,))
    rep = cur.fetchone()
    if rep:
        cur.execute("SELECT * FROM entreprises WHERE id=%s", (rep['entreprise_id'],))
        ent = cur.fetchone()
        conn.close()
        return ent, rep

    code = f"ENT-{phone[-9:]}"  # ex: ENT-691234567
    cur.execute("INSERT INTO entreprises (code_entreprise) VALUES (%s) ON CONFLICT (code_entreprise) DO NOTHING RETURNING *", (code,))
    ent = cur.fetchone()
    if not ent:
        cur.execute("SELECT * FROM entreprises WHERE code_entreprise=%s", (code,))
        ent = cur.fetchone()

    cur.execute("INSERT INTO repondants (entreprise_id, phone_whatsapp, current_state) VALUES (%s,%s,'S0') RETURNING *", (ent['id'], phone))
    rep = cur.fetchone()
    conn.commit(); conn.close()
    return ent, rep

def save_reponse(entreprise_id, repondant_id, code, valeur, libre=None):
    conn = get_conn(); cur = conn.cursor()
    cur.execute("""
        INSERT INTO reponses (entreprise_id, repondant_id, question_code, reponse_valeur, reponse_libre)
        VALUES (%s,%s,%s,%s,%s)
        ON CONFLICT (entreprise_id, repondant_id, question_code)
        DO UPDATE SET reponse_valeur=EXCLUDED.reponse_valeur, reponse_libre=EXCLUDED.reponse_libre
    """, (entreprise_id, repondant_id, code, valeur, libre))
    conn.commit(); conn.close()

def update_state(repondant_id, new_state, entreprise_updates=None):
    conn = get_conn(); cur = conn.cursor()
    cur.execute("UPDATE repondants SET current_state=%s, last_message_at=NOW() WHERE id=%s", (new_state, repondant_id))
    if entreprise_updates:
        sets = ", ".join([f"{k}=%s" for k in entreprise_updates.keys()])
        cur.execute(f"UPDATE entreprises SET {sets}, updated_at=NOW() WHERE id=(SELECT entreprise_id FROM repondants WHERE id=%s)", (*entreprise_updates.values(), repondant_id))
    conn.commit(); conn.close()

def update_entreprise_field(entreprise_id, field, value):
    conn = get_conn(); cur = conn.cursor()
    cur.execute(f"UPDATE entreprises SET {field}=%s, updated_at=NOW() WHERE id=%s", (value, entreprise_id))
    conn.commit(); conn.close()