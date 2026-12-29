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

    def new_connection(self):
        return pymysql.connect(
            host=self.DB_host,
            port=self.DB_port,
            user=self.DB_user,
            password=self.DB_password,
            database=self.DB_name
        )

    def AddLine(self,connection,Data:str):
    
        with connection.cursor() as cursor:
            if(self.Is_Line_Exists(connection,Data)):
                return -1
            sql = "INSERT INTO production_lines (code) VALUES (%s)"
            cursor.execute(sql,(Data))    
            return 1
                 
    def Is_Line_Exists(self,connection,Data):
        
        with connection.cursor() as cursor:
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
    
    def Get_Lines_ID(self,connection,name):
        sql = "SELECT id FROM production_lines WHERE code = %s"
        
        with connection.cursor(pymysql.cursors.DictCursor) as cursor:
            cursor.execute(sql, (name,))
            row = cursor.fetchone()
            return row["id"] if row else None
        
    def GetLines(self,connection):
        with connection.cursor() as cursor:
            sql = "SELECT code FROM production_lines"
            cursor.execute(sql)
            rows = cursor.fetchall()
            return [row[0] for row in rows]


    def Delete_Line(self, connection,Data):
        
        with connection.cursor() as cursor:
            cursor.execute(
                "DELETE FROM production_lines WHERE code = %s",
                (Data,),
                )
            deleted = cursor.rowcount
            return 1 if deleted > 0 else -1
     
    def Add_Postions(self,connection,line_id,number,Name):
        
        with connection.cursor() as cursor:
            sql = "SELECT id FROM stations WHERE line_id = %s AND number = %s"
            cursor.execute(sql,(line_id,number))
            row = cursor.fetchone()
            exists = row is not None
            if(exists):
               return -1
            sql = "INSERT INTO stations (line_id,number,name) VALUES (%s,%s,%s)"
            cursor.execute(sql,(line_id,number,Name))
            return 1
    def GetStations(self,connection, line_code: str):
        sql = """
            SELECT s.id, s.number
            FROM stations AS s
            JOIN production_lines AS l ON s.line_id = l.id
            WHERE l.code = %s
            ORDER BY s.number
        """

        # This request owns its connection. DictCursor returns named fields.
        with connection.cursor(pymysql.cursors.DictCursor) as cursor:
            cursor.execute(sql, (line_code,))
            return cursor.fetchall()
        
    def ChangeStationName(self,connection,line_id,number,line_name):
        sql = """
            UPDATE stations 
            SET name = %s
            WHERE id = %s
        """

        with connection.cursor() as cursor:
            sql = "SELECT id FROM stations WHERE line_id = %s AND number = %s"
            cursor.execute(sql,(line_id,number))
            row = cursor.fetchone()
            exists = row is not None
            if(exists):
               return -1
            sql = """
            UPDATE stations 
            SET name = %s
            WHERE id = %s
            """
            cursor.execute(sql,(line_name,line_id))
            return 1