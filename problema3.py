def knapsack_01(proyectos, capacidad):
    n = len(proyectos)

    dp = [[0] * (capacidad + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        nombre, costo, roi = proyectos[i - 1]

        for w in range(capacidad + 1):
            if costo > w:
                dp[i][w] = dp[i - 1][w]
            else:
                dp[i][w] = max(dp[i - 1][w], roi + dp[i - 1][w - costo])

    
    seleccionados = []
    w = capacidad

    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            nombre, costo, roi = proyectos[i - 1]
            seleccionados.append(nombre)
            w -= costo

    seleccionados.reverse()

    return dp, seleccionados


# PRUEBA
proyectos = [
    ("HealthTech", 3, 7),
    ("AI Startup", 5, 9),
    ("GreenTech", 2, 4),
    ("Fintech", 4, 6)
]

tabla, seleccion = knapsack_01(proyectos, 10)

print("ROI máximo:", tabla[-1][-1])
print("Proyectos seleccionados:", seleccion)