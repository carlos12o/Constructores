class persona:
    def __init__(self, nombre, apellido):
        self.nombre = nombre
        self.apellido = apellido
    
    # Metodo GET
    @property

    def nombre(self):
        return self._nombre
    
    #Metodo SET
    @nombre.setter
    def nombre(self, nuevo_nombre):
        self._nombre = nuevo_nombre