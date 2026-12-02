from database.DB_connect import DBConnect
from model.stazione import Stazione


class DAO:
    @staticmethod
    def get_tratte(anno):
        pass




    @staticmethod
    def get_stazioni():
        cnx = DBConnect.get_connection()
        stazioni = {}

        if cnx is None :
            print("Errore nella connessione al Db")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = ("select * from stazione s")

        try :
            cursor.execute(query)
            for l in cursor :
                s = Stazione(int(l["id"]),l["nome"],l["localita"],float(l["altitudine"]),int(l["binari"]),bool(l["attiva"]))
                stazioni[int(l["id"])] = s

        except Exception as e:
            print(f"Errore durante la query : get_stazioni() -->{e}")
            stazioni = None
        finally:
            cursor.close()
            cnx.close()

        return stazioni




