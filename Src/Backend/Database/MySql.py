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
        # try:
        #     with connection.cursor() as cursor:
        #         sql = "INSERT INTO production_lines (code) VALUES (%s)"
        #         cursor.execute(sql,("SAB-01"))
        #     connection.commit()
        # finally:
        #     connection.close()