from Excepciones import (
    CampoVacioException,
    EntradaInvalidaException,
    TelefonoInvalidoException,
    FlotanteInvalidoException,
    EnteroInvalidoExcepcion
)
class validaciones:

    @staticmethod
    def es_cadena_valida(entrada, campo="cadena"):
        if entrada is None or entrada.strip() == "":
            raise CampoVacioException(campo)

        if not all(c.isalpha() or c.isspace() for c in entrada):
            raise EntradaInvalidaException(campo, entrada)

        return True


    @staticmethod
    def es_telefono_valido(entrada, campo="telefono"):
        if entrada is None or entrada.strip() == "":
            raise CampoVacioException(campo)

        if len(entrada) != 10 or not entrada.isdigit():
            raise TelefonoInvalidoException(campo, entrada)

        return True


    @staticmethod
    def es_decimal_valido(entrada, campo="decimal"):
        if entrada is None or entrada.strip() == "":
            raise CampoVacioException(campo)

        try:
            valor = float(entrada)
        except ValueError:
            raise FlotanteInvalidoException(campo, entrada)

        if valor <= 0:
            raise FlotanteInvalidoException(
                mensaje=f"El campo '{campo}' debe contener un numero decimal mayor a cero."
            )

        return True


    @staticmethod
    def es_entero_valido(entrada, campo="entero"):
        if entrada is None or entrada.strip() == "":
            raise CampoVacioException(campo)

        try:
            valor = int(entrada)
        except ValueError:
            raise EnteroInvalidoExcepcion(campo, entrada)

        if valor <= 0:
            raise EnteroInvalidoExcepcion(
                mensaje=f"El campo '{campo}' debe contener un nmero entero mayor a cero."
            )

        return True



