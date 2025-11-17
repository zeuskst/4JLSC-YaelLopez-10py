import pyodbc
from tkinter import messagebox
class Registro:
    def __init__(self):
        self.link = (
            "DRIVER={ODBC Driver 17 for SQL Server};"
            "SERVER=LAPTOP-28BR3PVP\\SQLEXPRESS;"
            "DATABASE=Base;"
            "Trusted_Connection=yes;"
            "Encrypt=yes;"
            "TrustServerCertificate=yes;"
        )
    def Insertar(self,nombre,apellidos,telefono,estatura,edad,genero):
        try:

             conexion=pyodbc.connect(self.link)
             cursor=conexion.cursor()
             cursor.execute("INSERT INTO Registro (Nombre, Apellidos, Telefono, Estatura, Edad, Genero) VALUES (?,?,?,?,?,?)",
                       (nombre,apellidos,telefono,estatura,edad,genero))
             conexion.commit()
             cursor.close()
             conexion.close()
             return True
        except pyodbc.Error as e:
                messagebox.showerror("Error", f"Ocurrio un error al insertar los datos:\n{str(e)}")
                return False
    def Buscar(self,nombre):
        try:
            conexion=pyodbc.connect(self.link)
            cursor=conexion.cursor()
            cursor.execute("SELECT * FROM Registro WHERE Nombre LIKE ?", ('%'+nombre+'%'))
            resultado=cursor.fetchall()
            cursor.close()
            conexion.close()
            return resultado
        except pyodbc.Error as e:
             messagebox.showerror("Error", f"Ocurrio un error al buscar los datos:\n{str(e)}")
             return None
    def MostrarTodos(self):
        try:
            conexiom=pyodbc.connect(self.link)
            cursor=conexiom.cursor()
            cursor.execute("SELECT * FROM Registro")  
            resultado=cursor.fetchall()
            cursor.close()
            conexiom.close()
            return resultado
        except pyodbc.Error as e:
             messagebox.showerror("Error", f"Ocurrio un error al mostrar los datos:\n{str(e)}")
             return None
