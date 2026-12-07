from database.DB_connect import DBConnect
from model.Stazione import Stazione
from model.Tratta import Tratta

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    @staticmethod
    def get_stazioni():
        db = DBConnect.get_connection()
        cursor = db.cursor()
        query = """SELECT *
                    FROM stazione"""
        cursor.execute(query)
        risultato = {}
        for row in cursor.fetchall():
            stazione = Stazione(
                id=row[0],
                nome= row[1],
                località= row[2],
                altitudine= row[3],
                binari= row[4],
                attività= row[5]
            )
            risultato[stazione.id]=stazione
        return risultato

    @staticmethod
    def get_tratte(time):
        db = DBConnect.get_connection()
        cursor = db.cursor()
        query = f"""SELECT id_stazione1, id_stazione2
                    FROM tratta
                    WHERE anno<={time}"""
        cursor.execute(query)
        risultato = []
        for row in cursor.fetchall():
            tratta = [row[0], row[1]]
            risultato.append(tratta)
        return risultato

    # TODO


