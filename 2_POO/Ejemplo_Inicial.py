#Definicion de Clase

# class <Nombre de la clase>(<supec clase>): -Tambien llamada Clase padre
    #def __init__(self, <parametros>): -Metodo constructor
    #   <expresion> - Contenido del metodo constructor
    
    #def <nombre del metodo>(self, <parametros>): -Metodo de la clase
    
#Ejemplo aplicativo

# Definición
class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
        
    def saluda(self, otra_persona):
        return f'Hola {otra_persona.nombre}, me llamo {self.nombre}.'
        
#Usos - Instanciacion de objetos
#Cuando se crea un objeto de la clase Persona, se llama al metodo constructor __init__
# * * Todos los metodos reciben self como primer parametro, que hace referencia al objeto que se esta creando 
# Instancias privadas inicializan con el prefijo __, por ejemplo: self.__nombre = nombre
david = Persona('David', 35)
erika = Persona('Erika', 32)

##Imprimir prueba
print(david.saluda(erika))

