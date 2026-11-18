def decimal_to_binary(decimal):
    binary = bin(decimal).replace('0b', '').zfill(8)
    return 'db' + binary + 'db'