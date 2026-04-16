class Forma:
    def area(self):
        pass

class Retangulo(Forma):
    def __init__(self, largura, altura):
        self.largura = largura
        self.altura = altura
    def area(self):
        return self.largura * self.altura
class Triangulo(Forma):
    def __init__(self, largura, altura):
        self.largura = largura
        self.altura = altura
    def area(self):
        return (self.largura * self.altura)/2
class Trapezio(Forma):
    def __init__(self,bm,altura,bma):
        self.bm = bm
        self.altura = altura
        self.bma = bma
    def area(self):
        return ((self.bm + self.bma) * self.altura)/2
    
formas = [Retangulo(10,5), Triangulo(10,5), Trapezio(2, 10,20)]
for forma in formas:
    print("A area é", forma.area())
        