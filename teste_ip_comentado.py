# Matricula1 – Nome completo do aluno 1
# Matricula2 – Nome completo do aluno 2

# ---------------------------------------------------------------------------
# DEFINIÇÃO DA REDE
# Cada equipamento (máquina ou roteador) é um dicionário com:
#   nome  -> identificação (m1, r1, ...)
#   ips   -> lista de interfaces, cada uma com 'ip' e 'mascara' (8, 16 ou 24)
#   rotas -> lista de rotas, cada uma com rede 'destino', 'mascara' e o
#            'roteador' (IP do próximo salto). Destino 0.0.0.0/0 é a rota padrão,
#            que serve para qualquer endereço.
# ---------------------------------------------------------------------------
rede = [
    {'nome': 'm1',
     'ips': [{'ip': '200.17.143.126', 'mascara': 24}],
     'rotas': [{'destino': '0.0.0.0', 'mascara': 0, 'roteador': '200.17.143.31'}]},
    {'nome': 'm2',
     'ips': [{'ip': '200.17.143.19', 'mascara': 24}],
     'rotas': [{'destino': '0.0.0.0', 'mascara': 0, 'roteador': '200.17.143.31'}]},
    {'nome': 'm3',
     'ips': [{'ip': '200.17.143.119', 'mascara': 24}],
     'rotas': [{'destino': '0.0.0.0', 'mascara': 0, 'roteador': '200.17.143.31'}]},
    {'nome': 'r1',
     'ips': [{'ip': '16.12.15.1', 'mascara': 8},
             {'ip': '200.17.143.31', 'mascara': 24}],
     'rotas': [{'destino': '0.0.0.0', 'mascara': 0, 'roteador': '16.12.15.2'}]},
    {'nome': 'm4',
     'ips': [{'ip': '16.12.15.5', 'mascara': 8}],
     'rotas': [{'destino': '0.0.0.0', 'mascara': 0, 'roteador': '16.12.15.2'}]},
    {'nome': 'r2',
     'ips': [{'ip': '16.12.15.2', 'mascara': 8}, {'ip': '168.151.93.2', 'mascara': 16}, {'ip': '231.116.193.21', 'mascara': 24}],
     'rotas': [{'destino': '200.17.143.0', 'mascara': 24, 'roteador': '16.12.15.1'}]},
    {'nome': 'm5', 'ips': [{'ip': '231.116.193.22', 'mascara': 24}],
     'rotas': [{'destino': '0.0.0.0', 'mascara': 0, 'roteador': '231.116.193.21'}]},
    {'nome': 'm6',
     'ips': [{'ip': '231.116.193.122', 'mascara': 24}],
     'rotas': [{'destino': '0.0.0.0', 'mascara': 0, 'roteador': '231.116.193.21'}]},
    {'nome': 'm7',
     'ips': [{'ip': '231.116.193.71', 'mascara': 24}],
     'rotas': [{'destino': '0.0.0.0', 'mascara': 0, 'roteador': '231.116.193.21'}]},
    {'nome': 'm8',
     'ips': [{'ip': '168.151.93.42', 'mascara': 16}],
     'rotas': [{'destino': '0.0.0.0', 'mascara': 0, 'roteador': '168.151.93.2'}]},
]


# ---------------------------------------------------------------------------
# FUNÇÕES AUXILIARES DE ENDEREÇAMENTO
# ---------------------------------------------------------------------------
def ip_valido(ip):
    """True se ip é uma string no formato a.b.c.d com cada parte de 0 a 255."""
    partes = str(ip).split('.')       # "200.17.143.1" -> ['200','17','143','1']
    if len(partes) != 4:              # precisa ter exatamente 4 partes
        return False
    for p in partes:
        # cada parte deve ser só dígitos e não passar de 255
        if not p.isdigit() or int(p) > 255:
            return False
    return True


def mesma_rede(t1, t2):
    """t1 e t2 são tuplas (ip, mascara). True se estão na mesma rede.

    Duas máquinas estão na mesma rede quando os octetos que a máscara cobre
    são iguais. Máscara 8 -> 1 octeto, 16 -> 2 octetos, 24 -> 3 octetos.
    Exemplo: 200.17.143.126/24 e 200.17.143.19/24 -> True (200.17.143 igual).
    """
    ip1, mascara1 = t1
    ip2, mascara2 = t2
    if mascara1 != mascara2:          # máscaras diferentes: nunca na mesma rede
        return False
    n = mascara1 // 8                 # quantos octetos identificam a rede
    return ip1.split('.')[:n] == ip2.split('.')[:n]


def busca_equipamento(rede, ip):
    """Procura na rede o equipamento que possui o IP; retorna None se não achar."""
    for equip in rede:
        for i in equip['ips']:
            if i['ip'] == ip:
                return equip
    return None


# ---------------------------------------------------------------------------
# VERIFICAÇÃO DA TOPOLOGIA
# ---------------------------------------------------------------------------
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
            erros.append('Nome não definido')
        if not ips:
            erros.append(f'IP não definido: {nome}')
            ips = []                  # lista vazia para os laços abaixo não falharem
        if not rotas:
            erros.append(f'Rotas inexistentes: {nome}')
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


# ENVIO DE PACOTES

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


def envia_icmp(rede, atual, pacote_original, mensagem):
    """Avisa a origem do erro com um pacote ICMP, enviado de volta pela rede."""
    print(' ', mensagem)
    # regra: nunca gerar ICMP como resposta a um erro de outro ICMP
    if pacote_original['proto'] == 'ICMP':
        return
    # o ICMP sai de onde o erro aconteceu e volta para a origem do pacote original
    icmp = {'origem': atual, 'destino': pacote_original['origem'], 'ttl': 5,
            'proto': 'ICMP', 'dados': mensagem + ' ' + str(pacote_original)}
    envia_pacote(rede, icmp)          # usa as mesmas regras de envio do IP


def leia_envio():
    """Pede ao usuário origem, destino e dado. Dado vazio encerra o programa."""
    origem = input('\nIP origem: ').strip()
    destino = input('IP destino: ').strip()
    dado = input('Dado a transmitir (vazio para sair): ')
    return origem, destino, dado


def novo_pacote(origem, destino, dados):
    """Monta um pacote IP no formato pedido, com TTL inicial 5."""
    return {'origem': origem, 'destino': destino, 'ttl': 5, 'proto': 'IP', 'dados': dados}


# PROGRAMA PRINCIPAL

# antes de qualquer envio, confere se a rede está consistente
erros = verifica_topologia(rede)
if erros:
    print('Topologia com problemas:')
    for e in erros:
        print(' -', e)
    raise SystemExit                  # rede com erro: encerra o programa

# testes pedidos: m1->m5, m2->m3, m4->m8 e um caso sem rota
envia_pacote(rede, novo_pacote('200.17.143.126', '231.116.193.22', 'm1 para m5'))
envia_pacote(rede, novo_pacote('200.17.143.19', '200.17.143.119', 'm2 para m3'))
envia_pacote(rede, novo_pacote('16.12.15.5', '168.151.93.42', 'm4 para m8'))
envia_pacote(rede, novo_pacote('200.17.143.126', '8.8.8.8', 'sem rota'))

# envio digitado pelo usuário (mesma estrutura do NetSimul.py):
# repete enquanto o dado digitado não for vazio
ip_origem, ip_destino, dado = leia_envio()
while dado:
    if ip_valido(ip_origem) and ip_valido(ip_destino):
        envia_pacote(rede, novo_pacote(ip_origem, ip_destino, dado))
    else:
        print('IP inválido')
    ip_origem, ip_destino, dado = leia_envio()