from banco import conectar
from despesas import inserir_despesa
from despesas import listar_despesa
from despesas import atualizar_despesa
from despesas import deletar_despesa
conn = conectar()

while True:

    menu = int(input("----CONTROLE DE DESPESAS----\n\n1. insira sua despesa\n\n2. veja suas despesas\n\n3. atualize sua despesa\n\n4. exclua sua despesa\n\n5. sair do programa\n\nopção: "))

    match menu:
        case 1:
            descricao = input("diga o que você comprou: ")
            valor = float(input("preencha o valor: "))
            data = input("insira a data de quando fez a compra: ")
            inserir_despesa(conn, descricao, valor, data)
        case 2:
            listar_despesa(conn)
        case 3:
            id = input("insira o id da despesa: ")
            descricao = input("diga o que você comprou: ")
            valor = float(input("preencha o valor: "))
            data = input("insira a data de quando fez a compra: ")
            atualizar_despesa(conn,id, descricao, valor, data)
        case 4:
            id = input("insira o id da despesa que quer apagar: ")
            deletar_despesa(conn, id)
        case 5:
            print("Você saiu do programa")
            break
        case _:
            print("Opção invalida")