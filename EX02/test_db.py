def test_conexao_1(db_connection):
    assert "Conexão Global Estabelecida" in db_connection


def test_conexao_2(db_connection):
    assert "Conexão Global Estabelecida" in db_connection