import re

FINANCE_WORDS = [
    "accountant", "accounting", "finance", "financial", "controller", "treasury",
    "audit", "auditor", "tax", "fp&a", "risk", "credit", "investment", "banker",
    "banking", "trader", "trading", "portfolio", "actuary", "underwriter",
    "compliance", "aml", "kyc", "payroll", "procurement", "bookkeeper", "quant",
]

IT_WORDS = [
    "software", "engineer", "developer", "devops", "sre", "data scientist",
    "data engineer", "data analyst", "machine learning", "backend", "frontend",
    "full stack", "fullstack", "cloud", "security", "infrastructure", "platform",
    "tester", "sysadmin", "network", "database", "cybersecurity", "architect",
    "mobile", "ios", "android",
]


def _compile(words):
    # (?<![a-z]) and (?![a-z]) mean "not inside a longer word",
    # so "tax" matches "Tax Manager" but not "Syntax".
    return [re.compile(rf"(?<![a-z]){re.escape(w)}(?![a-z])") for w in words]


FINANCE = _compile(FINANCE_WORDS)
IT = _compile(IT_WORDS)


def classify_title(title):
    """Return 'finance', 'it' or 'other'. IT wins if both match."""
    text = title.lower()
    if any(p.search(text) for p in IT):
        return "it"
    if any(p.search(text) for p in FINANCE):
        return "finance"
    return "other"