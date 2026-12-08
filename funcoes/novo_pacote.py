
def novo_pacote(origem, destino, dados):
    """Monta um pacote IP no formato pedido, com TTL inicial 5."""
    return {'origem': origem, 'destino': destino, 'ttl': 5, 'proto': 'IP', 'dados': dados}