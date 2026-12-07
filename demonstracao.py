"""Demonstração de controles defensivos com eventos sintéticos, sem rede."""
eventos = [False, False, False, True]
for protegido in (False, True):
    falhas = 0
    print('Com controles' if protegido else 'Sem controles')
    for numero, senha_validada in enumerate(eventos, 1):
        if protegido and falhas >= 3:
            resultado = 'limite de tentativas atingido'
        elif not senha_validada:
            falhas += 1
            resultado = 'negado'
        elif protegido:
            resultado = 'MFA exigido; acesso não concedido'
        else:
            resultado = 'acesso concedido no modelo fictício'
        print(f'Evento {numero}: {resultado}')
print('Teste adicional: senha validada sem segundo fator -> acesso negado pelo MFA (modelo).')
