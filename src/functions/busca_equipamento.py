def busca_equipamento(rede, ip):
    """Procura na rede o equipamento que possui o IP; retorna None se não achar."""
    for equip in rede:
        for i in equip['ips']:
            if i['ip'] == ip:
                return equip
    return None