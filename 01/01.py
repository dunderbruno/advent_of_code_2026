from collections import Counter
import math

with open("E:\\git\\advent_of_code_2026\\01\\input.txt", "r") as file:
    data = file.read().strip().splitlines()

contagem = Counter(data).most_common()

tres_primeiros = [int(i[0]) for i in contagem[:3]]
tres_ultimos = [int(i[0]) for i in contagem[-3:]]

resultado_a = math.prod(tres_primeiros)
resultado_b = math.prod(tres_ultimos)

print(resultado_a)
print(resultado_b)