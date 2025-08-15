class Celular:
    def __init__(self, marca, modelo, camara):
        self.marca = marca
        self.modelo = modelo
        self.camara =camara + " canon"
    
    # metodo
    # toda funcion dentro de una clase es un metodo
    def funcionxd(hi):
        print(hi) 
    
    funcionxd("HOLA MUNDO")

celular1 = Celular( "samsung","S23","48MP")
celular2 = Celular( "apple","Iphone 15","96MP")
celular3 = Celular( "samsung","S23","48MP")

print(celular1.modelo)
print(celular2.modelo)
print(celular3.camara)

