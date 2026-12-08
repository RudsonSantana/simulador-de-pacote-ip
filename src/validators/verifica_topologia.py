from validators.ip_valido import ip_valido 
from validators.mesma_rede import mesma_rede

def verifica_topologia(rede):
    """Retorna a lista de problemas encontrados (lista vazia = rede correta)."""
    erros = []
    ips_vistos = []                   # IPs já encontrados, para achar duplicados

    for equip in rede:
        nome = equip.get('nome')      # .get evita erro se a chave não existir
        ips = equip.get('ips')
        rotas = equip.get('rotas')

        # --- campos obrigatórios ---
        if not nome:
            erros.append(f'Nome não definido no ip: {ips[0]['ip']}')
        if not ips:
            erros.append(f'IP não definido na máquina: {nome}')
            ips = []                  # lista vazia para os laços abaixo não falharem
        if not rotas:
            erros.append(f'Rotas inexistentes no equipamento: {nome}')
            rotas = []

        # --- verificação de cada IP do equipamento ---
        for i in ips:
            if not ip_valido(i['ip']):
                erros.append(f'IP inválido: {nome} ({i["ip"]})')
            elif i['ip'] in ips_vistos:
                erros.append(f'IP duplicado: {nome} ({i["ip"]})')
            ips_vistos.append(i['ip'])
            if i['mascara'] not in (8, 16, 24):
                erros.append(f'Máscara errada: {nome} ({i["mascara"]})')

        # --- verificação de cada rota ---
        for r in rotas:
            if not ip_valido(r['roteador']):
                erros.append(f'IP inválido: {nome} (roteador {r["roteador"]})')
                continue              # sem IP válido não dá para comparar redes
            # o roteador precisa estar em uma das redes do próprio equipamento
            na_rede = False
            for i in ips:
                if ip_valido(i['ip']) and mesma_rede((r['roteador'], i['mascara']), (i['ip'], i['mascara'])):
                    na_rede = True
            if not na_rede:
                erros.append(f'Roteador fora da rede: {nome} ({r["roteador"]})')

    return erros