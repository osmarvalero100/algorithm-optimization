def fibonacci_recursive(n):
    if n == 0 or n == 1:
        return 1

    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)

def fibonacci_dinamico(n, memo = {}):
    if n == 0 or n == 1:
        return 1
    
    try:
        return memo[n]
    except KeyError:
        resultado = fibonacci_dinamico(n - 1) + fibonacci_dinamico(n - 2, memo)
        memo[n] = resultado

        return resultado


n = int(input('Escoge un número: '))
#resultado = fibonacci_recursive(n)
resultado = fibonacci_dinamico(n)
print(resultado)
    