import pymysql.cursors
from .DataBase import DataBase

class MySqlDatabase(DataBase):
    def __init__(self,host : str, port: str, user: str ,password : str,DBName:str):
        self.DB_host = host
        self.DB_port = int(port)
        self.DB_user = user
        self.DB_password = password
        self.DB_name = DBName

    def connect(self):
        connection = pymysql.connect(host= self.DB_host ,port= self.DB_port,
                                     user= self.DB_user,password= self.DB_password,
                                     database=self.DB_name)
        return connection
    def AddLine(self,Data:str,connection):
        try:
            with connection.cursor() as cursor:
                sql = "SELECT id FROM production_lines WHERE code = %s"
                cursor.execute(sql,(Data))
                row = cursor.fetchone()
                exists = row is not None
                if(exists):
                    return -1
                sql = "INSERT INTO production_lines (code) VALUES (%s)"
                cursor.execute(sql,(Data))
                connection.commit()
                return 1
        finally:
            connection.close()
        
    def GetLines(self,connection):
        try:
            with connection.cursor() as cursor:
                sql = "SELECT code FROM production_lines"
                cursor.execute(sql)
                rows = cursor.fetchall()
                return [row[0] for row in rows]
        finally:
            connection.close() 
    def Add_Postions(self,connection,Data):
        try:
            with connection.cursor() as cursor:
                sql = "SELECT id FROM production_lines WHERE code = %s"
                cursor.execute(sql,(Data))
                row = cursor.fetchone()
                exists = row is not None
                if(exists):
                    return -1
                sql = "INSERT INTO production_lines (code) VALUES (%s)"
                cursor.execute(sql,(Data))
                connection.commit()
                return 1
        finally:
            connection.close()
        