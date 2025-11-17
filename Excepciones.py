class validacionExcepcion(Exception):
    def __init__(self, mensaje, inner=None):
        super().__init__(mensaje)
        self.inner = inner


class EnteroInvalidoExcepcion(validacionExcepcion):
    def __init__(self, campo=None, valor=None, mensaje=None):
        if mensaje is not None:
            super().__init__(mensaje)
        elif campo is not None and valor is not None:
            super().__init__(f"El campo '{campo}' con valor '{valor}' no es un entero valido.")
        else:
            super().__init__("\"El valor ingresado no es un numero entero valido o es menor o igual a cero.\"")


class FlotanteInvalidoException(Exception):
    def __init__(self, campo=None, valor=None, mensaje=None):
        if mensaje is not None:
            super().__init__(mensaje)
        elif campo is not None and valor is not None:
            super().__init__(f"El campo '{campo}' con valor '{valor}' no es un numero decimal valido.")
        else:
            super().__init__("El valor ingresado no es un numero decimal valido o es menor o igual a cero.")


class TelefonoInvalidoException(Exception):
    def __init__(self, campo=None, valor=None, mensaje=None):
        if mensaje is not None:
            super().__init__(mensaje)
        elif campo is not None and valor is not None:
            super().__init__(f"El campo '{campo}' con valor '{valor}' no es un telefono valido. Debe contener exactamente 10 digitos numericos.")
        else:
            super().__init__("El telefono debe contener exactamente 10 digitos numericos.")


class EntradaInvalidaException(Exception):
    def __init__(self, campo=None, valor=None, mensaje=None):
        if mensaje is not None:
            super().__init__(mensaje)
        elif campo is not None and valor is not None:
            super().__init__(f"El campo '{campo}' con valor '{valor}' contiene caracteres no permitidos. Solo se permiten letras y espacios.")
        else:
            super().__init__("La entrada debe contener solo letras y espacios.")


class CampoVacioException(Exception):
    def __init__(self, campo=None):
        if campo is not None:
            super().__init__(f"El campo '{campo}' es obligatorio y no puede estar vacio.")
        else:
            super().__init__("El campo no puede estar vacio.")
     
