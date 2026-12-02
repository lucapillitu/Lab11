from database.DB_connect import DBConnect
from model.stazione import Stazione


class DAO:
    @staticmethod
    def get_tratte(anno):
        cnx = DBConnect.get_connection()
        tratte = [] #lista di tratte

        if cnx is None :
            print("Errore nella connessione del DB")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = ("SELECT id_stazione1 AS s1, id_stazione2 AS s2 FROM tratta t WHERE anno <= %s")

        try :
            cursor.execute(query, (anno,))

            for l in cursor:
                tratte.append([l["s1"],l["s2"]])


        except Exception as e:
            print(f"Errore nella esecuzione della query: get_tratte() --> {e}")
            tratte = []

        finally:
            cursor.close()
            cnx.close()

        return tratte












    @staticmethod
    def get_stazioni():
        cnx = DBConnect.get_connection()
        stazioni = {}

        if cnx is None :
            print("Errore nella connessione al DB")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = ("select * from stazione s")

        try :
            cursor.execute(query)
            for l in cursor :
                s = Stazione(int(l["id"]),l["nome"],l["localita"],float(l["altitudine"]),int(l["binari"]),bool(l["attiva"]))
                stazioni[int(l["id"])] = s

        except Exception as e:
            print(f"Errore durante la query : get_stazioni() --> {e}")
            stazioni = None
        finally:
            cursor.close()
            cnx.close()

        return stazioni




