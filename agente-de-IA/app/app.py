# app.py

def soma(a, b):
    """
    Calcula a soma de dois números.
    """
    return a + b

def divisao(a, b):
    """
    Calcula a divisão de dois números.
    Lança ValueError se o divisor for zero.
    """
    if b == 0:
        raise ValueError("O divisor não pode ser zero!")
    return a / b

def e_par(numero):
    """
    Verifica se um número é par.
    Retorna True se for par, False caso contrário.
    """
    if not isinstance(numero, int):
        raise TypeError("A entrada deve ser um número inteiro!")
    return numero % 2 == 0