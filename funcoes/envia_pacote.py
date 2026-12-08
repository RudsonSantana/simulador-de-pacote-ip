from funcoes.busca_equipamento import busca_equipamento
from funcoes.proximo_salto import proximo_salto
from funcoes.envia_icmp import envia_icmp
def envia_pacote(rede, pacote):
    """Simula a entrega do pacote (IP ou ICMP), mostrando cada salto."""
    print(f'\nEnviando {pacote["proto"]}: {pacote["origem"]} -> {pacote["destino"]}')

    # a origem precisa existir na rede
    if busca_equipamento(rede, pacote['origem']) is None:
        print('IP de origem não existe')
        return

    atual = pacote['origem']          # "IP atual": onde o pacote está agora
    while True:
        # chegou ao destino: mostra o pacote e termina
        if atual == pacote['destino']:
            print('Entregue:', pacote)
            return

        # descobre o próximo salto; se não houver, é erro de rota
        proximo = proximo_salto(rede, atual, pacote['destino'])
        if proximo is None:
            envia_icmp(rede, atual, pacote, 'Sem rota para o host')
            return

        # dá o salto: gasta 1 de TTL e mostra o caminho
        pacote['ttl'] -= 1
        print(f'  {atual} -> {proximo} (ttl={pacote["ttl"]})')
        atual = proximo

        # TTL zerou antes de chegar ao destino: pacote descartado
        if pacote['ttl'] == 0 and atual != pacote['destino']:
            envia_icmp(rede, atual, pacote, 'TTL excedido')
            return
