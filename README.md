# KWH-Coin – eine Kryptowährung für Überschussstrom

Eigene Blockchain in Python, deren **Mining-Schwierigkeit dem aktuellen Strompreis folgt**. Ist Strom günstig, weil gerade viel erneuerbare Energie im Netz ist, wird das Mining leichter. So wird vor allem dann gemint, wenn Überschussstrom vorhanden ist.

Teamprojekt im Modul *Energieinformatik* an der OTH Regensburg, Sommersemester 2025 (4 Personen, Note 1,7).

## Funktionen

- **Blockchain von Grund auf:** Blöcke, Block-Header, Proof of Work, Merkle Root, persistente Speicherung der Chain
- **Eigene Kryptografie:** Elliptische Kurve secp256k1, Signaturen und Bitcoin-ähnliche Adressen (Base58)
- **Transaktionen nach dem UTXO-Modell** mit Mempool, Gebühren und Coinbase-Belohnung
- **Dynamische Schwierigkeit:** Der Ziel-Hash wird anhand des Börsenstrompreises der [SMARD-API](https://www.smard.de) der Bundesnetzagentur angepasst
- **Wallet-Web-App (Flask):** Konto anlegen, anmelden, Kontostand sehen und KWH senden
- **Multithreading:** Mining und Webserver laufen parallel
- **Tests** mit pytest

## Mein Anteil

Repository angelegt; Schwierigkeitsberechnung, Transaktionen im Block, Merkle Root, Speichern der Chain, Multithreading und die ersten Tests.

## Starten

Voraussetzung: Python 3.10 oder neuer.

```bash
pip install flask waitress requests pycryptodome base58 pytest
PYTHONPATH=. python Blockchain/backend/core/blockchain.py
```

Das startet das Mining und die Wallet unter http://127.0.0.1:5000. Tests: `PYTHONPATH=. pytest Blockchain/tests`.

## Aufbau

```
Blockchain/backend/core/   Blockchain, Blöcke, Transaktionen, Elliptische Kurve
Blockchain/frontend/       Flask-Wallet mit Templates
client/                    Konten anlegen, Kontostand, KWH senden
data/                      gespeicherte Chain und Test-Konten
```

Hinweis: Die Konten in `data/account` sind reine Testdaten ohne Wert.

## Team

Vier Personen, unter anderem David Trieu, Florian Lankes und Tobias Pöhnl.
