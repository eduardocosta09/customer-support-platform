def classify_ticket(message: str) -> str:
    msg = message.lower()
    if any(w in msg for w in ["erro", "sistema", "login"]):
        return "TI"
    if any(w in msg for w in ["pagamento", "boleto", "fatura"]):
        return "Financeiro"
    if any(w in msg for w in ["contrato", "financiamento", "imóvel"]):
        return "Comercial"
    return "Geral"
