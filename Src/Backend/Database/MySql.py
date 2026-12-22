import pymysql.cursors
from .DataBase import DataBase

INSERTS = {"line":("INSERT INTO production_lines (code) VALUES (%s)"),
           "station":("INSERT INTO station (line_id,number,name) VALUES (%s,%s,%s)")} 


class MySqlDatabase(DataBase):
    def __init__(self,host : str, port: str, user: str ,password : str,DBName:str):
        self.DB_host = host
        self.DB_port = int(port)
        self.DB_user = user
        self.DB_password = password
        self.DB_name = DBName
        self.connection : pymysql.Connection | None = None

    def new_connection(self):
        return pymysql.connect(
            host=self.DB_host,
            port=self.DB_port,
            user=self.DB_user,
            password=self.DB_password,
            database=self.DB_name
        )

    def connect(self):
        self.connection = self.new_connection()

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
            if self.connection.open:
                self.connection.close()
    def Is_Line_Exists(self,Data):
        with self.connection.cursor() as cursor:
            if type(Data) == str:
                sql = "SELECT id FROM production_lines WHERE code = %s"
            elif type(Data) == int:
                sql = "SELECT id FROM production_lines WHERE id = %s"
            else:
                return False
            cursor.execute(sql,(Data))
            row = cursor.fetchone()
            exists = row is not None
            if(not exists):
                return False
            else:
                return True
    
    def Get_Lines_ID(self,name):
        try:
            with self.connection.cursor() as cursor:
                sql = "SELECT id FROM production_lines WHERE code = %s"
                cursor.execute(sql,name)
                row = cursor.fetchone()
                return row[0] if row else None
        finally:
            if self.connection.open:
                self.connection.close()
        
    def GetLines(self):
        try:
            with self.connection.cursor() as cursor:
                sql = "SELECT code FROM production_lines"
                cursor.execute(sql)
                rows = cursor.fetchall()
                return [row[0] for row in rows]
        finally:
            if self.connection.open:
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
            if self.connection.open:
                self.connection.close()     
    def Add_Postions(self,line_id,number,Name):
        try:
            with self.connection.cursor() as cursor:
                sql = "SELECT id FROM stations WHERE line_id = %s AND number = %s"
                cursor.execute(sql,(line_id,number))
                row = cursor.fetchone()
                exists = row is not None
                if(exists):
                    return -1
                sql = "INSERT INTO stations (line_id,number,name) VALUES (%s,%s,%s)"
                cursor.execute(sql,(line_id,number,Name))
                self.connection.commit()
                return 1
        finally:
            if self.connection.open:
                self.connection.close()

    def GetStations(self, line_code: str):
        sql = """
            SELECT s.id, s.number
            FROM stations AS s
            JOIN production_lines AS l ON s.line_id = l.id
            WHERE l.code = %s
            ORDER BY s.number
        """

        # This request owns its connection. DictCursor returns named fields.
        with self.new_connection() as connection:
            with connection.cursor(pymysql.cursors.DictCursor) as cursor:
                cursor.execute(sql, (line_code,))
                return cursor.fetchall()
