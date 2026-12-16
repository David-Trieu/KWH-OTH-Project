"""End-to-End-Test fuer den UTXO-Cache: mehrere Bloecke minen und Wechselgeld
aus einer teilweise ausgegebenen Transaktion erneut ausgeben."""
import time

import pytest

from Blockchain.backend.core.blockchain import Blockchain, ZERO_HASH
from Blockchain.backend.core.Tx import REWARD
from client.accountInfo import accountInfo
from client.sendKWH import SendKWH

MINER = '1LWxEfevJUFv73hVGmqJ72ZwfqYv1GzMUk'
OTHER = '16pnD6ySQ7cqJLNQJh7eXbF6UGQyVPRUqp'
COIN = 1000
EASY_TARGET = 2 ** 256 - 1


@pytest.fixture
def chain(monkeypatch):
    bc = Blockchain({}, {})
    # Kein Netzwerkzugriff auf die Strompreis-API und sofortiges "Mining".
    bc.last_price_check_time = time.time()
    bc.current_target = EASY_TARGET
    blocks = []
    monkeypatch.setattr(bc, 'safeInDB', lambda block: blocks.extend(block))
    bc.blocks = blocks
    return bc


def mine(bc):
    if not bc.blocks:
        bc.addBlock(0, ZERO_HASH)
    else:
        last = bc.blocks[-1]
        bc.addBlock(last['Height'] + 1, last['BlockHeader']['block_hash'])


def send(bc, sender, receiver, amount):
    tx = SendKWH(sender, receiver, amount, bc.utxos).prepareTransaction()
    assert tx is not False, f"Transaktion {sender} -> {receiver} ({amount}) konnte nicht erstellt werden"
    script_pubkey = SendKWH(sender, receiver, amount, bc.utxos).scriptPubKey(sender)
    for i in range(len(tx.tx_ins)):
        assert tx.verify_input(i, script_pubkey)
    # Jeder Input muss auf einen existierenden, unverbrauchten Output zeigen.
    for tx_in in tx.tx_ins:
        prev = bc.utxos[tx_in.prev_tx.hex()]
        assert prev.tx_outs[tx_in.prev_index] is not None
    bc.MemPool[tx.TxId] = tx
    return tx


def total_unspent(bc):
    return sum(o.amount for tx in bc.utxos.values() for o in tx.tx_outs if o is not None)


def balance(bc, address):
    return accountInfo(address, bc.utxos).getBalance()


def test_spending_change_of_partially_spent_transaction(chain):
    for _ in range(3):
        mine(chain)

    # Miner -> Other: 2 Coins, 900 Einheiten Wechselgeld zurueck an den Miner
    send(chain, MINER, OTHER, 2)
    mine(chain)

    # Other gibt Output 0 der vorherigen Transaktion aus -> Transaktion ist
    # danach nur noch teilweise unverbraucht (Wechselgeld des Miners).
    send(chain, OTHER, MINER, 1)
    mine(chain)

    # Miner gibt jetzt u. a. genau dieses Wechselgeld aus.
    send(chain, MINER, OTHER, 2)
    mine(chain)

    mined_blocks = len(chain.blocks)
    # Gebuehren landen in der Coinbase, es entsteht und verschwindet also kein Geld.
    assert total_unspent(chain) == mined_blocks * REWARD * COIN
    assert balance(chain, MINER) + balance(chain, OTHER) == mined_blocks * REWARD
