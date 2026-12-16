"""Einstiegspunkt: startet Mining und Web-Wallet (http://127.0.0.1:5000).

    pip install -r requirements.txt
    python main.py
"""
from Blockchain.backend.core.blockchain import run

if __name__ == "__main__":
    run()
