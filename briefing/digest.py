"""AI-free fallback: headline digests for sections whose desk could not run.

Used when a Claude Code run fails (plan usage limit, expired token, outage).
The rest of the report is still produced; the affected sections list ranked
headlines from the feeds, clearly labelled as such.
"""

from __future__ import annotations

from briefing.ingest import Item

NOTE = ("*Solo titoli automatici: l'analisi di questa sezione non è stata generata in questa "
        "edizione (limite di utilizzo di Claude o guasto).*")


def _line(it: Item) -> str:
    title = it.title.replace("[", "(").replace("]", ")")
    head = f"[{title}]({it.link})" if it.link else title
    out = f"- **{head}** — {it.source}, {it.published:%d %b %H:%M} UTC"
    if it.summary:
        out += f"  \n  {it.summary[:280]}"
    return out


def section(items: list[Item], limit: int = 8) -> str:
    if not items:
        return NOTE + "\n\nNessun titolo recente dai feed per questa sezione."
    return NOTE + "\n\n" + "\n".join(_line(i) for i in items[:limit])


def glance(items: list[Item], limit: int = 10) -> str:
    """Front-page fallback when the editor run fails: the top-ranked headlines."""
    if not items:
        return "Nessun titolo recente disponibile."
    return ("*Titoli principali per rilevanza (riassunto non disponibile in questa edizione).*\n\n"
            + "\n".join(f"- **{i.title}** ({i.source})" for i in items[:limit]))
