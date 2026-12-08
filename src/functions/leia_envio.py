def leia_envio():
    """Pede ao usuário origem, destino e dado. Dado vazio encerra o programa."""
    origem = input('\nIP origem: ').strip()
    destino = input('IP destino: ').strip()
    dado = input('Dado a transmitir (vazio para sair): ')
    return origem, destino, dado