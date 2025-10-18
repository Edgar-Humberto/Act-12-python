from Conexion import ConexionBD
from Validaciones import Registro # Asegúrate de que modelos.py esté en el mismo directorio

class RegistrosBD:
    """Clase para consultas a MySQL utilizando ConexionBD."""

    def __init__(self, host, port, user, password, database):
        self.conexion_obj = ConexionBD(host, port, user, password, database)

    def insertar(self, reg: Registro):
        """Método para insertar un nuevo registro en la base de datos."""

        sql = """
            INSERT INTO registros (Nombre, Apellido, Telefono, Estatura, Edad, Genero)
            VALUES ( %s, %s, %s, %s, %s, %s)
        """

        conexion = None
        cursor = None
        try:
            conexion = self.conexion_obj.conectar()
            cursor = conexion.cursor()
            valores = (reg.nombres, reg.apellidos, reg.telefono, reg.estatura,reg.edad, reg.genero)
            cursor.execute(sql, valores)
            conexion.commit()
        finally:
            if cursor:
                try:
                    cursor.close()
                except Exception:
                    pass
            if conexion:
                try:
                    conexion.close()
                except Exception:
                    pass




