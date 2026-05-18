import mysql.connector as mc
from mysql.connector import Error
from typing import cast

def prepare_query_data(donnees: dict):
    colonnes = ', '.join(donnees.keys())
    placeholders = ', '.join(['%s'] * len(donnees))
    values = list(donnees.values())
    return colonnes, placeholders, values

class DAO:
    def __init__(self, host, user, password, dbname) -> None:
        self.host     = host
        self.user     = user
        self.password = password
        self.database = dbname

    def get_connection(self):
        return cast(mc.MySQLConnection ,mc.connect(
            host     = self.host,
            user     = self.user,
            password = self.password,
            database = self.database,
            use_pure = True
        ))
    
    # Create

    def insert(self, con: mc.MySQLConnection, table: str, donnees: dict):
        try:
            colonnes, placeholders, values = prepare_query_data(donnees)
            stmt = f"INSERT INTO {table} ({colonnes}) VALUES ({placeholders})"

            cursor = con.cursor()
            cursor.execute(stmt, values)
            con.commit()

            return cursor.lastrowid
        except Error as e:
            con.rollback()
            raise RuntimeError(f"Erreur d'insertion : {e}")

    # Read
    # Note : malgré `con.cursor(dictionary=True)`, le type de retour n'est pas reconnu comme étant list[dict],
    # donc je dois ajouter #type: ignore après chaque appel du DAO pour ne pas avoir d'erreurs
    # même les IA elles savent pas comment faire :')

    def select_all(self, con: mc.MySQLConnection, table: str, colonnes: list[str] | None = None):
        try:
            cols = ', '.join(colonnes) if colonnes else '*'
            stmt = f"SELECT {cols} FROM {table}"

            cursor = con.cursor(dictionary=True)
            cursor.execute(stmt)
            return cursor.fetchall()
        except Error as e:
            raise RuntimeError(f"Erreur de sélection : {e}")

    def select_by_id(self, con: mc.MySQLConnection, table: str, id: int, colonnes: list[str] | None = None):
        try:
            cols = ', '.join(colonnes) if colonnes else '*'
            stmt = f"SELECT {cols} FROM {table} WHERE id = %s"

            cursor = con.cursor(dictionary=True)
            cursor.execute(stmt, (id,))
            return cursor.fetchone()
        except Error as e:
            raise RuntimeError(f"Erreur de sélection par id : {e}")

    def select_where(self, con: mc.MySQLConnection, table: str, conditions: dict, colonnes: list[str] | None = None):
        try:
            cols  = ', '.join(colonnes) if colonnes else '*'
            where = ' AND '.join(f"{k} = %s" for k in conditions)
            stmt  = f"SELECT {cols} FROM {table} WHERE {where}"

            cursor = con.cursor(dictionary=True)
            cursor.execute(stmt, list(conditions.values()))
            return cursor.fetchall()
        except Error as e:
            raise RuntimeError(f"Erreur de sélection conditionnelle : {e}")

    # Update

    def update(self, con: mc.MySQLConnection, table: str, donnees: dict, id: int):
        try:
            set_clause = ', '.join(f"{k} = %s" for k in donnees)
            stmt = f"UPDATE {table} SET {set_clause} WHERE id = %s"
            values = list(donnees.values()) + [id]

            cursor = con.cursor()
            cursor.execute(stmt, values)
            con.commit()

            return cursor.rowcount
        except Error as e:
            con.rollback()
            raise RuntimeError(f"Erreur de mise à jour : {e}")

    def update_where(self, con: mc.MySQLConnection, table: str, donnees: dict, conditions: dict):
        try:
            set_clause = ', '.join(f"{k} = %s" for k in donnees)
            where      = ' AND '.join(f"{k} = %s" for k in conditions)
            stmt       = f"UPDATE {table} SET {set_clause} WHERE {where}"
            values     = list(donnees.values()) + list(conditions.values())

            cursor = con.cursor()
            cursor.execute(stmt, values)
            con.commit()

            return cursor.rowcount
        except Error as e:
            con.rollback()
            raise RuntimeError(f"Erreur de mise à jour conditionnelle : {e}")

    # Delete

    def delete(self, con: mc.MySQLConnection, table: str, id: int):
        try:
            stmt = f"DELETE FROM {table} WHERE id = %s"

            cursor = con.cursor()
            cursor.execute(stmt, (id,))
            con.commit()

            return cursor.rowcount
        except Error as e:
            con.rollback()
            raise RuntimeError(f"Erreur de suppression : {e}")

    def delete_where(self, con: mc.MySQLConnection, table: str, conditions: dict):
        try:
            where  = ' AND '.join(f"{k} = %s" for k in conditions)
            stmt   = f"DELETE FROM {table} WHERE {where}"

            cursor = con.cursor()
            cursor.execute(stmt, list(conditions.values()))
            con.commit()

            return cursor.rowcount
        except Error as e:
            con.rollback()
            raise RuntimeError(f"Erreur de suppression conditionnelle : {e}")
        
    # Extra
    # Cette fonction permet de récuper le schéma d'une table pour pouvoir prompter dynamiquement les informations
    # nécessaires à l'ajout dans une table :)

    def get_table_columns(self, con: mc.MySQLConnection, table: str):
        try:

            stmt = """SELECT COLUMN_NAME, DATA_TYPE, COLUMN_DEFAULT, EXTRA
            FROM INFORMATION_SCHEMA.COLUMNS WHERE TABLE_SCHEMA = %s AND TABLE_NAME = %s"""

            cursor = con.cursor(dictionary=True)
            cursor.execute(stmt, (self.database, table))
            return cursor.fetchall()

        except Exception as e:
            print(e)