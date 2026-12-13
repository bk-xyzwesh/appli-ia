import os
import requests
import streamlit as st

OLLAMA = os.getenv("OLLAMA_URL", "http://ollama:11434")
MODEL = os.getenv("MODEL", "llama3.2:1b")

SYSTEM_PROMPT = os.getenv(
    "SYSTEM_PROMPT",
    "Tu es un assistant utile qui répond en français."
)

st.title("Mon assistant IA")
st.caption("Assistant de révision pour étudiants")

if "msgs" not in st.session_state:
    st.session_state.msgs = []

for m in st.session_state.msgs:
    st.chat_message(m["role"]).write(m["content"])

if prompt := st.chat_input("Posez votre question"):

    st.session_state.msgs.append({
        "role": "user",
        "content": prompt
    })

    st.chat_message("user").write(prompt)

    with st.spinner("Réflexion..."):

        messages = [
            {"role": "system", "content": SYSTEM_PROMPT}
        ] + st.session_state.msgs

        try:
            r = requests.post(
                f"{OLLAMA}/api/chat",
                json={
                    "model": MODEL,
                    "messages": messages,
                    "stream": False
                },
                timeout=300
            )

            r.raise_for_status()

            data = r.json()
            answer = data["message"]["content"]

        except requests.exceptions.ConnectionError:
            answer = (
                "Impossible de contacter Ollama. "
                "Vérifiez que le conteneur est démarré."
            )

        except requests.exceptions.Timeout:
            answer = "Le serveur met trop de temps à répondre."

        except requests.exceptions.HTTPError:
            answer = (
                "Erreur du serveur Ollama. "
                "Vérifiez que le modèle est téléchargé avec : "
                f"ollama pull {MODEL}"
            )

        except (ValueError, KeyError):
            answer = "La réponse reçue par Ollama est incorrecte."

        except requests.exceptions.RequestException:
            answer = "Une erreur de communication est survenue."

        except Exception:
            answer = "Une erreur inattendue est survenue."

    st.session_state.msgs.append({
        "role": "assistant",
        "content": answer
    })

    st.chat_message("assistant").write(answer)