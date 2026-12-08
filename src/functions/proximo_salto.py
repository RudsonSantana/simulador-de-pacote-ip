from functions.busca_equipamento import busca_equipamento
from validators.mesma_rede import mesma_rede

def proximo_salto(rede, atual, destino):
    """Decide para qual IP o pacote vai a partir do IP 'atual'.

    Retorna o IP do próximo salto, ou None se não houver como entregar.
    """
    equip = busca_equipamento(rede, atual)

    # 1) O destino está em uma rede à qual o equipamento está ligado?
    #    Então a entrega é direta, se o IP destino realmente existir.
    for i in equip['ips']:
        if mesma_rede((destino, i['mascara']), (i['ip'], i['mascara'])):
            if busca_equipamento(rede, destino):
                return destino
            return None               # a rede existe, mas a máquina não

    # 2) Caso contrário, procura uma rota que sirva para o destino
    #    e envia o pacote ao roteador indicado nela.
    for r in equip['rotas']:
        if mesma_rede((destino, r['mascara']), (r['destino'], r['mascara'])):
            return r['roteador']

    return None                       # nenhuma rota encontrada