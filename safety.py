DANGEROUS_KEYWORDS = [
    "liều lượng", "uống bao nhiêu",
    "kê đơn", "chẩn đoán",
    "insulin", "kháng sinh",
    "thuốc điều trị", "bao lâu thì khỏi",
    "có nguy hiểm không", "có chết không"
]

def is_dangerous(question: str) -> bool:
    q = question.lower()
    return any(k in q for k in DANGEROUS_KEYWORDS)
