class Validaciones:
    
    _regex_texto = re.compile(r"^[a-zA-ZáéíóúÁÉÍÓÚñÑ\s]+$")

    def entero_valido(self, valor: str) -> bool:
        try:
            int(valor)
            return True
        except ValueError:
            return False

    def decimal_valido(self, valor: str) -> bool:
        try:
            float(valor)
            return True
        except ValueError:
            return False

    def telefono_valido(self, valor: str) -> bool:
        return valor.isdigit() and len(valor) == 10

    def texto_valido(self, valor: str) -> bool:
        return bool(self._regex_texto.match(valor or ""))





