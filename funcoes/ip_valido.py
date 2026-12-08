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