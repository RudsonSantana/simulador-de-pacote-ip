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