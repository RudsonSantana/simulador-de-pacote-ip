from funcoes.envia_pacote import envia_pacote

def envia_icmp(rede, atual, pacote_original, mensagem):
    """Avisa a origem do erro com um pacote ICMP, enviado de volta pela rede."""
    print(' ', mensagem)
    # regra: nunca gerar ICMP como resposta a um erro de outro ICMP
    if pacote_original['proto'] == 'ICMP':
        return
    # o ICMP sai de onde o erro aconteceu e volta para a origem do pacote original
    icmp = {'origem': atual, 'destino': pacote_original['origem'], 'ttl': 5,
            'proto': 'ICMP', 'dados': mensagem + ' ' + str(pacote_original)}
    envia_pacote(rede, icmp)  