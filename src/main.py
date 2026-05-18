import tabulate as tab
from colorama import Fore, Style
import db.dao as dao
import dotenv, os, sys

from repl import repl_command, COMMANDS
running = True

dotenv.load_dotenv('./.env')

# Welcome & Goodbye messages
welc_msg = """Bienvenue dans le manager de jdr. Utilisez la commande
`help` pour afficher les différentes
Bon jeu !"""

gb_msg = """A bientot !"""

db = dao.DAO(
    host    = os.getenv('HOST'),
    user    = os.getenv('USER'),
    password= os.getenv('PASSWORD'),
    dbname  = os.getenv('DB_NAME')
)

# Ignores :
# Permet de passer automatiquement le prompt d'une donnée si elle n'est pas utile (exemple : id, timestamp...)
ignore_extra = ['auto_increment']
ignore_datatype = ['timestamp']
@repl_command(help_text="Affiche les commandes disponibles")
def help():
    for cmd, meta in COMMANDS.items():
        print(f'{Fore.BLUE + Style.BRIGHT + cmd} {str(meta['sig']) + Style.RESET_ALL} -> {meta['help']}')

@repl_command(help_text="Ajoute une entrée dans une table spécifiée")
def add(table: str):
    try:
        columns = db.get_table_columns(db.get_connection(), table)
        if columns is None:
            raise Exception("Table not recognized")
        data = {}
    
        for col in columns:

            # Lire ligne 44 de db.dao pour les "#type: ignore"
            colname = col['COLUMN_NAME'] #type: ignore
            datatype = col['DATA_TYPE'] #type: ignore
            default = col['COLUMN_DEFAULT'] #type: ignore
            extra = col['EXTRA'] #type: ignore

            if datatype in ignore_datatype or extra in ignore_extra:
                continue

            inp = input(f'{colname}> ')
            data[colname] = inp
    
        db.insert(db.get_connection(), table, data)
    except Exception as e:
        print(Fore.RED, e, Fore.RESET)

@repl_command(help_text="Supprime une entrée d'une table selon un ID")
def delete(table: str, id: int):
    try:
        db.delete_where(
            db.get_connection(),
            table,
            {'id': id}
        )
    except Exception as e:
        print(Fore.RED, e, Fore.RESET)

@repl_command(help_text="Affiche la totalité des données d'une table")
def show(table: str):
    try:
        data = db.select_all(db.get_connection(), table)
        colnames = {
            col['COLUMN_NAME']: col['COLUMN_NAME'].capitalize().replace('_', ' ')  for col in db.get_table_columns(db.get_connection(), table)} #type: ignore
        print(
            tab.tabulate(data, colnames)
        )

    except Exception as e:
        print(Fore.RED, e, Fore.RESET)

@repl_command(help_text="Efface l'écran")
def clear():
    os.system('cls')

@repl_command(help_text="Quitter")
def exit():
    print(Fore.RED + Style.BRIGHT + gb_msg + Style.RESET_ALL)
    sys.exit(0)
    

# Boucle REPL
print(Style.BRIGHT, Fore.YELLOW, welc_msg, Style.RESET_ALL)
while running:
    try:
        line = input('jdr> ').strip()
    except (EOFError, KeyboardInterrupt) as e:
        print(Fore.RED, e, Fore.RESET)
        break

    if not line:
        continue

    cmd, _, rest = line.partition(" ")
    if cmd in COMMANDS:
        COMMANDS[cmd]['fn'](rest)
    else:
        print(Fore.YELLOW, f"La commande {cmd} n'existe pas", Fore.RESET)