#!/usr/bin/env python3
"""
Script principale per l'analisi dei log anonimizzati (Traccia 3).

Legge un file JSON contenente una lista di log, calcola:

- la lista degli utenti diversi che compaiono nei log;
- la lista degli eventi diversi che compaiono nei log;
- per ogni evento, il numero di occorrenze nei log;

e salva il risultato in un file JSON di output.

Uso da riga di comando:

    python main.py -i PERCORSO_INPUT -o PERCORSO_OUTPUT

Sono previsti valori di default per semplificare i test.
"""

import argparse

from io_log import leggi_log_da_file, scrivi_risultati_json
from analisi_log import crea_tabella_da_lista, analizza_log_da_tabella


def parse_args() -> argparse.Namespace:
    """
    Gestisce i parametri passati da riga di comando.

    Returns
    -------
    argparse.Namespace
        Oggetto contenente i parametri 'input' e 'output'.
    """
    parser = argparse.ArgumentParser(
        description="Analisi di log anonimizzati (utenti/eventi diversi e conteggi per evento)."
    )

    parser.add_argument(
        "-i",
        "--input",
        default="log.json",
        help="Percorso del file JSON di input (default: log.json)",
    )

    parser.add_argument(
        "-o",
        "--output",
        default="risultati.json",
        help="Percorso del file JSON di output (default: risultato.json)",
    )

    return parser.parse_args()


def main() -> None:
    """
    Funzione principale dello script.

    1. Legge il file di log JSON.
    2. Costruisce una Tabella2D_RO con i log.
    3. Analizza i log per ottenere le informazioni richieste.
    4. Salva le informazioni in formato JSON.
    """
    args = parse_args()

    try:
        lista_log = leggi_log_da_file(args.input)
        tabella_log = crea_tabella_da_lista(lista_log)
        risultati = analizza_log_da_tabella(tabella_log)
        scrivi_risultati_json(risultati, args.output)
        print(f"Analisi completata. Risultati salvati in: {args.output}")

    except FileNotFoundError:
        print(f"Errore: file di input '{args.input}' non trovato.")
    except ValueError as ve:
        print(f"Errore di validazione dei dati: {ve}")
    except Exception as e:
        # Gestione generica di qualunque altra eccezione inattesa
        print(f"Si è verificato un errore imprevisto: {e}")


if __name__ == "__main__":
    main()
