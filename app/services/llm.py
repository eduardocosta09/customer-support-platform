import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_response(message: str, category: str):
    try:
        prompt = f"Categoria: {category}. Mensagem: {message}. Responda de forma profissional."
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3
        )
        return response.choices[0].message.content, True
    except Exception:
        fallback = {
            "TI": "Solicitação técnica registrada.",
            "Financeiro": "Solicitação financeira registrada.",
            "Comercial": "Contato encaminhado ao time comercial.",
            "Geral": "Mensagem registrada."
        }
        return fallback.get(category, fallback["Geral"]), False
