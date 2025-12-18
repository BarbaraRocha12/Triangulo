class Triangulo:
    '''
    Representa um triângulo definido por três lados.
    '''
    
    def __init__(self, a, b, c):
        '''
        Inicializa o triângulo com os comprimentos dos lados a, b e c.
        '''
        self.a = a
        self.b = b
        self.c = c
               

    def perimetro(self):
        '''
        Retorna o perímetro do triângulo.
        '''
        return self.a + self.b + self.c
    

    def tipo_lado(self):
        '''
        Retorna o tipo do triângulo quanto aos lados:
        equilátero, isósceles ou escaleno.
        '''
        if self.a + self.b <= self.c or self.a + self.c <= self.b or self.b + self.c <= self.a:
            raise ValueError("Os lados não formam um triângulo")
        elif self.a == self.b and self.a == self.c:
            return 'equilátero'
        elif self.a != self.b and self.a != self.c and self.b != self.c:
            return 'escaleno'
        else:
            return 'isóceles'
        
        
t1 = Triangulo(3, 3, 3)
assert t1.perimetro() == 9
assert t1.tipo_lado() == "equilátero"

t2 = Triangulo(3, 4, 5)
assert t2.perimetro() == 12
assert t2.tipo_lado() == "escaleno"

t3 = Triangulo(5, 5, 8)
assert t3.tipo_lado() == "isóceles"

print("Todos os testes passaram!")

