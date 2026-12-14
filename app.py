# app.py - Version Finale Questionnaire Etude Distribution
import os, requests
from flask import Flask, request, jsonify, send_from_directory
from dotenv import load_dotenv
from messages import MESSAGES, AUTRE_MAP
from db import init_db, get_or_create_prospect, save_reponse, update_state, update_entreprise_field

load_dotenv()
app = Flask(__name__)
init_db()
SITE_DIRECTORY = os.path.join(app.root_path, "site-vitrine")

TOKEN = os.getenv("WHATSAPP_TOKEN")
PHONE_ID = os.getenv("WHATSAPP_PHONE_ID")
VERIFY_TOKEN = os.getenv("VERIFY_TOKEN", "safma123")

# --- TRANSITIONS = TON SCHEMA EXACT ---
TRANSITIONS = {
    "S0": {"Oui": "Q1", "Non": "END_REFUS"},
    "Q1": {"Oui": "Q2", "Non": "END_HORS_CIBLE"},
    "Q2": {"Oui, manuscrites": "Q3", "Oui, imprimées ou électroniques": "Q3", "Oui, les deux formats": "Q3", "Non": "END_NON_FACTURANT"},
    "Q3": {"*": "Q4"},
    "Q4": {"*": "Q5"},
    "Q5": {"*": "Q7"},
    "Q7": {
        "Oui, sur l'ensemble": "U1",
        "Oui, sur certains sites": "U1",
        "Non, mais avant oui": "A1",
        "Non, jamais": "N1",
        "Ne sait pas": "END_INCONNU_VERIFIER"
    },
    # U
    "U1": {"*": "U2"}, "U2": {"*": "U3a"},
    "U3a": {"*": "U3b"}, "U3b": {"*": "U4"},
    "U4": {"*": "U5"}, "U5": {"*": "U6"}, "U6": {"*": "U7"}, "U7": {"*": "Q8a"},
    # A
    "A1": {"*": "A2"}, "A2": {"*": "A3"}, "A3": {"*": "Q8a"},
    # N
    "N1": {"*": "N2"}, "N2": {"*": "N3"}, "N3": {"*": "Q8a"},
    # Commun D
    "Q8a": {"*": "Q8b"}, "Q8b": {"*": "Q9"},
    "Q9": {"*": "Q10"}, "Q10": {"*": "Q11"}, "Q11": {"*": "Q12"},
    # Recontact
    "Q12": {
        "Oui, pour préciser les besoins": "E2_ENTREPRISE",
        "Oui, aussi pour présentation solution": "E2_ENTREPRISE",
        "Non": "END_MERCI"
    },
    "E2_ENTREPRISE": {"*": "E3_CONTACT"},
    "E3_CONTACT": {"*": "E4_TELEPHONE"},
    "E4_TELEPHONE": {"*": "E5_EMAIL"},
    "E5_EMAIL": {"*": "E6_CANAL"},
    "E6_CANAL": {"*": "E6_HORAIRE"},
    "E6_HORAIRE": {"*": "END_MERCI"},
}

# Etats qui sont des précisions "Autre" -> après précision, on va à l'état suivant normal
AUTRE_NEXT = {
    "Q3_AUTRE": "Q4", "Q4_AUTRE": "Q5",
    "U3_AUTRE": "U4",  # Si U3b Autre, on va aussi à U4 - géré dans le code
    "U6_AUTRE": "U7", "A2_AUTRE": "A3",
    "N1_AUTRE": "N2", "N2_AUTRE": "N3",
    "Q8a_AUTRE": "Q8b", "Q10_AUTRE": "Q11", "Q11_AUTRE": "Q12",
}

END_STATES = ["END_REFUS", "END_HORS_CIBLE", "END_NON_FACTURANT", "END_INCONNU_VERIFIER", "END_MERCI"]

@app.route("/", methods=["GET"])
def public_site():
    return send_from_directory(SITE_DIRECTORY, "index.html")

@app.route("/styles.css", methods=["GET"])
def public_site_styles():
    return send_from_directory(SITE_DIRECTORY, "styles.css")

@app.route("/favicon.svg", methods=["GET"])
def public_site_favicon():
    return send_from_directory(SITE_DIRECTORY, "favicon.svg")

def send_whatsapp(phone, state):
    msg = MESSAGES.get(state)
    if not msg: return
    url = f"https://graph.facebook.com/v21.0/{PHONE_ID}/messages"
    headers = {"Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json"}

    if "buttons" in msg:
        payload = {"messaging_product": "whatsapp", "to": phone, "type": "interactive",
            "interactive": {"type": "button", "body": {"text": msg["text"]},
            "action": {"buttons": [{"type": "reply", "reply": {"id": b, "title": b[:20]}} for b in msg["buttons"]]}}}
    elif "list" in msg:
        payload = {"messaging_product": "whatsapp", "to": phone, "type": "interactive",
            "interactive": {"type": "list", "body": {"text": msg["text"]},
            "action": {"button": "Choisir", "sections": [{"title": "Options", "rows": [{"id": o, "title": o[:24]} for o in msg["list"]]}]}}}
    else:
        payload = {"messaging_product": "whatsapp", "to": phone, "type": "text", "text": {"body": msg["text"]}}

    requests.post(url, headers=headers, json=payload)

@app.route("/webhook", methods=["GET"])
def verify():
    if request.args.get("hub.verify_token") == VERIFY_TOKEN:
        return request.args.get("hub.challenge")
    return "error", 403

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json
    try:
        value = data["entry"][0]["changes"][0]["value"]
        if "messages" not in value:
            return jsonify({"ok": True})
        msg = value["messages"][0]
        phone = msg["from"]

        if msg["type"] == "text":
            user_text = msg["text"]["body"].strip()
        elif msg["type"] == "interactive":
            user_text = msg["interactive"].get("button_reply", {}).get("title") or msg["interactive"].get("list_reply", {}).get("title")
        else:
            user_text = ""

        ent, rep = get_or_create_prospect(phone)
        current = rep["current_state"]

        # Commandes
        if user_text.upper() in ["START", "RECOMMENCER", "MENU"]:
            update_state(rep["id"], "S0")
            send_whatsapp(phone, "S0")
            return jsonify({"ok": True})

        # Premier message -> on envoie S0
        if current == "S0" and user_text.upper() not in ["OUI", "NON"]:
            send_whatsapp(phone, "S0")
            return jsonify({"ok": True})

        # Si on est dans un état AUTRE (précision), on sauvegarde comme libre
        if current in AUTRE_NEXT:
            # Retrouver la question d'origine: ex Q3_AUTRE -> Q3
            base_q = current.replace("_AUTRE", "")
            # Pour U3b Autre, on sauvegarde en U3b
            save_reponse(ent["id"], rep["id"], base_q, "Autre", libre=user_text)
            next_state = AUTRE_NEXT[current]
            # Cas spécial U3: si on venait de U3b, on va à U4, sinon aussi U4 - ok
            update_state(rep["id"], next_state)
            send_whatsapp(phone, next_state)
            return jsonify({"ok": True})

        # Sauvegarde normale
        save_reponse(ent["id"], rep["id"], current, user_text)

        # Mises à jour entreprise selon l'état
        if current == "Q1" and user_text == "Non":
            update_entreprise_field(ent["id"], "statut", "HORS_CIBLE")
        if current == "Q2" and user_text == "Non":
            update_entreprise_field(ent["id"], "statut", "NON_FACTURANT")
        if current == "Q1" and user_text == "Oui":
            update_entreprise_field(ent["id"], "est_admissible", True)
        if current == "Q7":
            parcours = {"Oui, sur l'ensemble": "U", "Oui, sur certains sites": "U", "Non, mais avant oui": "A", "Non, jamais": "N"}.get(user_text)
            if parcours:
                update_entreprise_field(ent["id"], "parcours", parcours)
            if user_text == "Ne sait pas":
                update_entreprise_field(ent["id"], "statut", "INCONNU")
        if current == "E2_ENTREPRISE":
            update_entreprise_field(ent["id"], "nom_entreprise", user_text)

        # Gestion Autre -> aller à l'état de précision
        if user_text == "Autre" and current in AUTRE_MAP:
            next_state = AUTRE_MAP[current]
            update_state(rep["id"], next_state)
            send_whatsapp(phone, next_state)
            return jsonify({"ok": True})

        # Transition normale
        next_state = TRANSITIONS.get(current, {}).get(user_text) or TRANSITIONS.get(current, {}).get("*") or "S0"

        # Cas spécial U3b Terminé -> on sauvegarde et on va à U4
        if current == "U3b" and user_text == "Terminé":
            next_state = "U4"

        # Cas spécial Q8b Aucune autre
        if current == "Q8b" and user_text == "Aucune autre":
            next_state = "Q9"

        # Fin
        if next_state in END_STATES:
            update_state(rep["id"], next_state, {"statut": "TERMINE" if next_state == "END_MERCI" else next_state})
        else:
            update_state(rep["id"], next_state)

        send_whatsapp(phone, next_state)

    except Exception as e:
        print("Erreur webhook:", e)
        import traceback; traceback.print_exc()
    return jsonify({"ok": True})

# --- Route pour voir les leads / export ---
@app.route("/admin/leads", methods=["GET"])
def leads():
    from db import get_conn
    conn = get_conn(); cur = conn.cursor()
    cur.execute("""
        SELECT e.code_entreprise, e.nom_entreprise, e.statut, e.parcours, r.phone_whatsapp, r.current_state, r.date_debut
        FROM entreprises e JOIN repondants r ON r.entreprise_id=e.id
        ORDER BY r.date_debut DESC
    """)
    rows = cur.fetchall(); conn.close()
    return jsonify(rows)

# --- Route indicateurs page 6 ---
@app.route("/admin/indicateurs", methods=["GET"])
def indicateurs():
    from db import get_conn
    conn = get_conn(); cur = conn.cursor()
    # Pénétration actuelle
    cur.execute("SELECT COUNT(*) FROM reponses WHERE question_code='Q7' AND reponse_valeur IN ('Oui, sur l''ensemble','Oui, sur certains sites')")
    utilisatrices = cur.fetchone()['count']
    cur.execute("SELECT COUNT(*) FROM reponses WHERE question_code='Q7' AND reponse_valeur != 'Ne sait pas'")
    connus = cur.fetchone()['count']
    cur.execute("SELECT COUNT(*) FROM reponses WHERE question_code='Q7' AND reponse_valeur='Oui, sur l''ensemble'")
    complet = cur.fetchone()['count']
    cur.execute("SELECT COUNT(*) FROM reponses WHERE question_code='U4' AND reponse_valeur IN ('4 Satisfait','5 Très satisfait')")
    satisfaits = cur.fetchone()['count']
    cur.execute("SELECT COUNT(*) FROM reponses WHERE question_code='U4'")
    total_u4 = cur.fetchone()['count']
    conn.close()
    return jsonify({
        "penetration_actuelle_%": round(utilisatrices / connus * 100, 1) if connus else 0,
        "deploiement_complet_%": round(complet / utilisatrices * 100, 1) if utilisatrices else 0,
        "satisfaction_%": round(satisfaits / total_u4 * 100, 1) if total_u4 else 0,
        "n_utilisatrices": utilisatrices,
        "n_statut_connu": connus,
        "n_repondants_U4": total_u4
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)), debug=bool(os.getenv("FLASK_DEBUG")))