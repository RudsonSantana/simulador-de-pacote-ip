from functions.envia_pacote import envia_pacote
from validators.ip_valido import ip_valido 
from validators.verifica_topologia import verifica_topologia
from functions.leia_envio import leia_envio
from functions.novo_pacote import novo_pacote
from data.redes import rede, rede2

# envia_pacote(rede, novo_pacote('200.17.143.126', '231.116.193.22', 'm1 para m5'))
# envia_pacote(rede, novo_pacote('200.17.143.19', '200.17.143.119', 'm2 para m3'))
# envia_pacote(rede, novo_pacote('16.12.15.5', '168.151.93.42', 'm4 para m8'))
# envia_pacote(rede, novo_pacote('200.17.143.126', '8.8.8.8', 'sem rota'))

# antes de qualquer envio, confere se a rede está consistente
erros = verifica_topologia(rede) + verifica_topologia(rede2)
if erros:
    print('Topologia com problemas:')
    for e in erros:
        print(' -', e)
    raise SystemExit                  # rede com erro: encerra o programa


# repete enquanto o dado digitado não for vazio
ip_origem, ip_destino, dado = leia_envio()
while dado:
    if ip_valido(ip_origem) and ip_valido(ip_destino):
        envia_pacote(rede, novo_pacote(ip_origem, ip_destino, dado))
    ip_origem, ip_destino, dado = leia_envio()