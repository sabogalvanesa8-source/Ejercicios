def cajero_greedy(monto, billetes):
    resultado = []
    restante = monto

    for billete in billetes:
        while restante >= billete:
            resultado.append(billete)
            restante -= billete

    return resultado, restante


# PRUEBA
billetes = [50000, 20000, 10000, 5000, 1000]
monto = 87500

res, restante = cajero_greedy(monto, billetes)

print("Billetes entregados:", res)
print("Monto restante:", restante)