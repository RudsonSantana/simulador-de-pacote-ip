from funcoes.envia_pacote import envia_pacote
from funcoes.ip_valido import ip_valido 
from funcoes.mesma_rede import mesma_rede
from funcoes.busca_equipamento import busca_equipamento
from funcoes.verifica_topologia import verifica_topologia
from funcoes.proximo_salto import proximo_salto
from funcoes.leia_envio import leia_envio
from funcoes.novo_pacote import novo_pacote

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
    {'nome': 'm2', 'ips': [{'ip': '200.17.143.19', 'mascara': 24}],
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









# ---------------------------------------------------------------------------
# VERIFICAÇÃO DA TOPOLOGIA
# ---------------------------------------------------------------------------


# ENVIO DE PACOTES

         # nenhuma rota encontrada





        # usa as mesmas regras de envio do IP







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