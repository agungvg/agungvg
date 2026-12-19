def record_charge(amount, ledger=[]):
    ledger.append(amount)
    return ledger


def average_charge(amounts):
    return sum(amounts) / len(amounts)




