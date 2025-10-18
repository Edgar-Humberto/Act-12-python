import mysql.connector

class ConexionBD:
    
    def __init__(self, host, port, user, password, database):
        self.host = host
        self.port = port # Asegúrate de proporcionar un puerto, e.g., 3306
        self.user = user
        self.password = password
        self.database = database

    def conectar(self):
        return mysql.connector.connect(
            host=self.host,
            port=self.port,
            user=self.user,
            password=self.password,
            database=self.database
        )



