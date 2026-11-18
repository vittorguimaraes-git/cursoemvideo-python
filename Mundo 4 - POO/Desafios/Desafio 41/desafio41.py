import sqlite3
from datetime import date

busca = input("Digite o nome do amigo: ").strip()

try:
    with sqlite3.connect("meubanco.db") as banco:
        banco.row_factory = sqlite3.Row
        cursor = banco.cursor()
        cursor.execute("SELECT * FROM amigos WHERE nome LIKE ?", (f"%{busca}%",))
        total = 0
        data_atual = date.today()

        for total, amigo in enumerate(cursor, start=1):

            try:
                nascimento = amigo["nascimento"]
                if not nascimento:
                    nascimento_formatado = "sem data de nascimento"
                else:
                    data_nascimento = date.fromisoformat(str(nascimento))
                    idade = data_atual.year - data_nascimento.year
                    nascimento_formatado = f"nasceu em {data_nascimento:%d/%m/%y} e tem {idade} anos"
            except ValueError:
                nascimento_formatado = f"data invalida"

            if (data_atual.month, data_atual.day) < (data_nascimento.month, data_nascimento.day):
                idade -= 1

            print(f"[{total}] - {amigo['nome']} {nascimento_formatado}")

        if total == 0:
            print(f"Nenhum registro encontrado com o nome '{busca}'.")
        else:
            print(f"Foram encontrados {total} registros com o nome '{busca}'.")





except Exception as erro:
    print(f"Erro: {erro}")
