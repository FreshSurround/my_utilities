'''este no va a ser el algoritmo mas eficiente'''

class ListAligned:
    def __init__(self):
        self.palabra_larga = ""

    def compare_len(self, str0, str1):
        if len(str0)<len(str1):
            self.palabra_larga = str1
            return self.palabra_larga
        else:
            return self.palabra_larga


    def sort(self):
        for i in range(len(palabras)):
            self.compare_len(self.palabra_larga, palabras[i])


    def draw_list(self, items):
        items = self.spaces(items)
        for i in range(len(items)):
            print(f"|  {items[i]}  |")


    def spaces(self, items):
        self.sort()
        for i in range(len(items)):
            items[i] += " "*(len(self.palabra_larga)-len(items[i]))
        return items


palabras = [
    "hi hi",
    "quiero",
    "chuchichuchi",
    "este es un texto cortito pero largo"
]


lista = ListAligned()

lista.draw_list(palabras)

