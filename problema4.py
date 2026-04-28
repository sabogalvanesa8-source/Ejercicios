def lcs(cadena1, cadena2):
    m = len(cadena1)
    n = len(cadena2)

    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if cadena1[i - 1] == cadena2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

   
    i, j = m, n
    resultado = []

    while i > 0 and j > 0:
        if cadena1[i - 1] == cadena2[j - 1]:
            resultado.append(cadena1[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1

    resultado.reverse()

    return dp, "".join(resultado)


# PRUEBA
v1 = "DEPLOY-PROD-DB-01"
v2 = "DEVELOP-DEBUG-01"

tabla, resultado = lcs(v1, v2)

print("LCS:", resultado)
print("Longitud:", len(resultado))