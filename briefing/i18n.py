"""Italian labels for everything the reader sees.

Section headings stay in English inside the code and in Claude's raw output (they are
the keys the pipeline matches on); they are translated only when the report is shown.
"""

from __future__ import annotations

from datetime import datetime

IT: dict[str, str] = {
    # Editions
    "Daily Intelligence Report": "Rapporto quotidiano",
    "Evening Update": "Aggiornamento serale",
    "Weekly Deep-Dive": "Approfondimento settimanale",
    # Parts
    "Front Page": "Prima pagina",
    "Europe & Italy": "Europa e Italia",
    "Great Powers": "Grandi potenze",
    "World Regions": "Regioni del mondo",
    "Security, Technology & Space": "Sicurezza, tecnologia e spazio",
    "Economy, Markets & Energy": "Economia, mercati ed energia",
    "Outlook": "Prospettive",
    "Analysis & Outlook": "Analisi e prospettive",
    # Daily sections
    "At a Glance": "In breve",
    "What It Means for You in Italy": "Cosa significa per te",
    "Markets Dashboard": "Cruscotto dei mercati",
    "Italy": "Italia",
    "European Union": "Unione Europea",
    "Italy in the EU & PNRR": "L'Italia nell'UE e il PNRR",
    "Across Europe": "Il resto d'Europa",
    "United States": "Stati Uniti",
    "China": "Cina",
    "Russia & Ukraine": "Russia e Ucraina",
    "Middle East & Gulf": "Medio Oriente e Golfo",
    "Indo-Pacific": "Indo-Pacifico",
    "BRICS+ & Global South": "BRICS+ e Sud globale",
    "Latin America": "America Latina",
    "Rest of the World": "Resto del mondo",
    "Investment Ideas": "Idee di investimento",
    "Defence & Security": "Difesa e sicurezza",
    "Cyber & Information Warfare": "Cyber e guerra dell'informazione",
    "Fact Check": "Fact check: notizie false o fuorvianti",
    "Technology & AI": "Tecnologia e intelligenza artificiale",
    "Space": "Spazio",
    "Global Economy & Central Banks": "Economia globale e banche centrali",
    "Markets & Finance": "Mercati e finanza",
    "Trade, Tariffs & Sanctions": "Commercio, dazi e sanzioni",
    "Energy & Critical Minerals": "Energia e minerali critici",
    "Market Implications": "Implicazioni per i mercati",
    "Market Opportunities & Risks": "Opportunità e rischi di mercato",
    "Country of the Day": "Paese del giorno",
    "How Others See It": "Come la vedono gli altri",
    "Scenarios": "Scenari",
    "What to Watch": "Da seguire nei prossimi 7 giorni",
    "Explained": "Spiegato bene",
    "Glossary": "Glossario",
    # Evening sections
    "What Changed Today": "Cosa è cambiato oggi",
    "World": "Mondo",
    "Markets Close": "Chiusura dei mercati",
    "Technology, Defence & Space": "Tecnologia, difesa e spazio",
    "Overnight & Tomorrow": "Stanotte e domani",
    # Weekly sections
    "The Week in One Page": "La settimana in una pagina",
    "Trends of the Week": "Le tendenze della settimana",
    "Deep Dive": "Approfondimento",
    "Market Implications of the Week": "Implicazioni per i mercati della settimana",
    "Scenario Scorecard": "Verifica degli scenari",
    "Week Ahead": "La settimana che arriva",
    # Market dashboard groups
    "Europe": "Europa",
    "Americas": "Americhe",
    "Rates": "Tassi",
    "Currencies": "Valute",
    "Commodities": "Materie prime",
}

_DAYS = ["lunedì", "martedì", "mercoledì", "giovedì", "venerdì", "sabato", "domenica"]
_MONTHS = ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio", "agosto",
           "settembre", "ottobre", "novembre", "dicembre"]


def t(text: str) -> str:
    return IT.get(text, text)


def date_it(dt: datetime, weekday: bool = True) -> str:
    """'giovedì 19 novembre 2026' (or '19 novembre 2026')."""
    core = f"{dt.day} {_MONTHS[dt.month - 1]} {dt.year}"
    return f"{_DAYS[dt.weekday()]} {core}" if weekday else core
