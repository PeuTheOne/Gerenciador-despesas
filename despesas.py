def inserir_despesa(conn, descricao, valor, data):
    cursor = conn.cursor()

    sql = """
    INSERT INTO despesas (descricao, valor, data)
    VALUES (%s, %s, %s)
    """

    valores = (descricao, valor, data)

    cursor.execute(sql, valores)
    conn.commit()

    print("Despesa inserida com sucesso!")


def listar_despesa(conn):
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM despesas")
    result = cursor.fetchall()

    for linha in result:
        print(linha)

def atualizar_despesa(conn, id, descricao, valor, data):
    cursor = conn.cursor()

    sql = """
    UPDATE despesas 
    SET descricao = %s, valor = %s, data = %s
    WHERE id = %s
    """
    valores = (descricao, valor, data, id) 

    cursor.execute(sql, valores)
    conn.commit()

    print("Despesa alterada com sucesso!")

def deletar_despesa(conn, id):
    cursor = conn.cursor()

    sql = """
    DELETE FROM despesas
    where id = %s
    """
    valores = (id,)

    cursor.execute(sql, valores)
    conn.commit()

    print("despesa removida com sucesso")

