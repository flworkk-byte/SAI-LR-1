# Лабораторна робота №2
# Тема: Нейронна реалiзацiя логiчних функцiй AND, OR, XOR
# Виконав: студент 4 курсу, гр. 404, Швиндiн Єгор


# Порогова функцiя активацiї
def activation(v):
    if v > 0:
        return 1
    else:
        return 0


# Нейрон OR: ваги w1 = 1, w2 = 1, порiг W0 = -1/2
# Розподiльча лiнiя: x1 + x2 = 1/2
def neuron_or(x1, x2):
    w1, w2, w0 = 1, 1, -0.5
    s = w1 * x1 + w2 * x2 + w0
    return activation(s)


# Нейрон AND: ваги w1 = 1, w2 = 1, порiг W0 = -3/2
# Розподiльча лiнiя: x1 + x2 = 3/2
def neuron_and(x1, x2):
    w1, w2, w0 = 1, 1, -1.5
    s = w1 * x1 + w2 * x2 + w0
    return activation(s)


# Нейрон XOR (другий шар) - комбiнує виходи OR i AND
# y1 = OR(x1, x2), y2 = AND(x1, x2)
# Ваги другого шару: w1 = 1, w2 = -1, порiг W0 = -1/2
# Розподiльча пряма в просторi (y1, y2): y1 - y2 = 1/2
def neuron_xor(x1, x2):
    y1 = neuron_or(x1, x2)
    y2 = neuron_and(x1, x2)
    w1, w2, w0 = 1, -1, -0.5
    s = w1 * y1 + w2 * y2 + w0
    return activation(s)


# Перевiрка - таблиця iстинностi
print("Таблиця iстинностi XOR через нейрони OR i AND")
print("-" * 45)
print(" x1 | x2 | OR(y1) | AND(y2) | XOR ")
print("-" * 45)

for x1 in [0, 1]:
    for x2 in [0, 1]:
        y1 = neuron_or(x1, x2)
        y2 = neuron_and(x1, x2)
        y = neuron_xor(x1, x2)
        print(f"  {x1} |  {x2} |   {y1}    |    {y2}    |  {y}  ")

print("-" * 45)
