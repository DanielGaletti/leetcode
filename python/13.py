class Solution:
    def romanToInt(self, s: str) -> int:
        roman_numerals = {
            'I': 1,
            'V': 5,
            'X': 10,
            'L': 50,
            'C': 100,
            'D': 500,
            'M': 1000
        }

        # Se o algarismo atual for menor que o próximo, subtrai (ex: IV = 4)
        # Caso contrário, soma (ex: VI = 6)

        size = len(s)
        valor_final = 0

        for i in range(size):
            atual = roman_numerals[s[i]]
            # último caractere não tem prox, trata como 0 para sempre somar, por isso usamos a condição de ternário aqui.
            prox = roman_numerals[s[i+1]] if i+1 < size else 0

            if atual < prox:
                valor_final -= atual
            else:
                valor_final += atual

        return valor_final