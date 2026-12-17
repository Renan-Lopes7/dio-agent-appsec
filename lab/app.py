
import sqlite3


def criar_banco():
    conexao = sqlite3.connect("usuarios.db")
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL
        )
    """)

    cursor.execute("SELECT COUNT(*) FROM usuarios")
    quantidade = cursor.fetchone()[0]

    if quantidade == 0:
        cursor.execute("INSERT INTO usuarios (nome) VALUES ('Renan')")
        cursor.execute("INSERT INTO usuarios (nome) VALUES ('Maria')")

    conexao.commit()
    conexao.close()


def buscar_usuario(nome):
    conexao = sqlite3.connect("usuarios.db")
    cursor = conexao.cursor()


    consulta = "SELECT * FROM usuarios WHERE nome = ?"

    cursor.execute(consulta, (nome,))
    resultado = cursor.fetchall()

    conexao.close()
    return resultado


if __name__ == "__main__":
    criar_banco()

    nome = input("Digite o nome do usuário: ")

    usuarios = buscar_usuario(nome)

    print("Resultado:", usuarios)
