import pymysql.cursors
from .DataBase import DataBase

class MySqlDatabase(DataBase):
    def __init__(self,host : str, port: str, user: str ,password : str,DBName:str):
        self.DB_host = host
        self.DB_port = int(port)
        self.DB_user = user
        self.DB_password = password
        self.DB_name = DBName
        self.connection : pymysql.Connection | None = None
    def connect(self):
        self.connection = pymysql.connect(host= self.DB_host ,port= self.DB_port,
                                     user= self.DB_user,password= self.DB_password,
                                     database=self.DB_name)
    def AddLine(self,Data:str):
        try:
            with self.connection.cursor() as cursor:
                if(self.Is_Line_Exists(Data)):
                    return -1
                sql = "INSERT INTO production_lines (code) VALUES (%s)"
                cursor.execute(sql,(Data))
                self.connection.commit()
                return 1
        finally:
            self.connection.close()
    def Is_Line_Exists(self,Data):
        with self.connection.cursor() as cursor:
            sql = "SELECT id FROM production_lines WHERE code = %s"
            cursor.execute(sql,(Data))
            row = cursor.fetchone()
            exists = row is not None
            if(not exists):
                return False
            else:
                return True
    
    def GetLines(self):
        try:
            with self.connection.cursor() as cursor:
                sql = "SELECT code FROM production_lines"
                cursor.execute(sql)
                rows = cursor.fetchall()
                return [row[0] for row in rows]
        finally:
            self.connection.close()
    def Delete_Line(self, Data):
        try:
            with self.connection.cursor() as cursor:
                cursor.execute(
                    "DELETE FROM production_lines WHERE code = %s",
                    (Data,),
                    )
                deleted = cursor.rowcount
            self.connection.commit()
            return 1 if deleted > 0 else -1
        finally:
            self.connection.close()     
    def Add_Postions(self,Data):
        try:
            with self.connection.cursor() as cursor:
                sql = "SELECT id FROM production_lines WHERE code = %s"
                cursor.execute(sql,(Data))
                row = cursor.fetchone()
                exists = row is not None
                if(exists):
                    return -1
                sql = "INSERT INTO production_lines (code) VALUES (%s)"
                cursor.execute(sql,(Data))
                self.connection.commit()
                return 1
        finally:
            self.connection.close()
        
    def Add_Position(self,Data):
        pass