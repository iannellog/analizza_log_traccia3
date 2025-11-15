"""
Modulo che contiene le funzioni per l'analisi dei log.

A partire da una Tabella2D_RO che contiene i log, estrae:

- la lista degli utenti diversi che compaiono nei log;
- la lista degli eventi diversi che compaiono nei log;
- per ogni evento, il numero di occorrenze nei log.
"""

from collections import defaultdict
from typing import Any, Dict

from utilities.griglia_di_liste_RO import Tabella2D_RO


def crea_tabella_da_lista(lista_log: list[list[Any]]) -> Tabella2D_RO:
    """
    Crea un oggetto Tabella2D_RO a partire da una lista di log.

    Parameters
    ----------
    lista_log : list[list[Any]]
        Lista di log, ognuno rappresentato come lista di 8 elementi.

    Returns
    -------
    Tabella2D_RO
        Tabella bidimensionale read-only con i log.
    """
    return Tabella2D_RO(lista_log)


def analizza_log_da_tabella(tabella: Tabella2D_RO) -> Dict[str, Any]:
    """
    Analizza i log contenuti nella Tabella2D_RO.

    Estrae:
        - la lista degli utenti diversi;
        - la lista degli eventi diversi;
        - il numero di volte che ciascun evento compare nei log.

    Si assume che per ogni riga (log):
        - indice 1 = identificativo utente
        - indice 4 = evento

    Parameters
    ----------
    tabella : Tabella2D_RO
        Tabella che contiene i log, una riga per log.

    Returns
    -------
    dict
        Dizionario con la seguente struttura:

        {
            "utenti_diversi": [lista di utenti unici],
            "eventi_diversi": [lista di eventi unici],
            "conteggio_eventi": {
                "evento1": <int>,
                "evento2": <int>,
                ...
            }
        }
    """
    n_righe, _ = tabella.size()

    utenti = set()
    eventi = set()
    conteggio_eventi = defaultdict(int)

    for i in range(n_righe):
        try:
            riga = tabella.get_riga(i)

            utente = riga[1]   # identificativo unico utente
            evento = riga[4]   # evento

            utenti.add(utente)
            eventi.add(evento)
            conteggio_eventi[evento] += 1

        except Exception:
            # Righe malformate o indicizzate male → ignorate, si continua
            continue

    # Convertiamo set e defaultdict in strutture JSON-friendly
    risultati: Dict[str, Any] = {
        "utenti_diversi": sorted(utenti),
        "eventi_diversi": sorted(eventi),
        "conteggio_eventi": dict(conteggio_eventi),
    }

    return risultati
