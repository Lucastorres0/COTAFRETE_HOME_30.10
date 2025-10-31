import cota_frete

def test_tabela_distancia_1():
    destino = 1
    distancia = cota_frete.tabela_distancia(destino)
    assert distancia == 102

def test_tabela_distancia_2():
    destino = 2
    distancia = cota_frete.tabela_distancia(destino)
    assert distancia == 112

def test_tabela_distancia_3():
    destino = 3
    distancia = cota_frete.tabela_distancia(destino)
    assert distancia == 98

def test_tabela_distancia_4():
    destino = 4
    distancia = cota_frete.tabela_distancia(destino)
    assert distancia == 2922

def test_tabela_distancia_5():
    destino = 5
    distancia = cota_frete.tabela_distancia(destino)
    assert distancia == 6294

def test_processa_embalagem_1():
    embalagem = 1
    fator = cota_frete.tabela_distancia(embalagem)
    assert fator == 0.26

def test_processa_embalagem_2():
    embalagem = 2
    fator = cota_frete.tabela_distancia(embalagem)
    assert fator == 0.37

# def test_processa_cota_frete():
#     altura = 1
#     largura = 2
#     profundidade = 3
#     embalagem = 6
#     peso = 4
#     fator = 1.26
#     distancia = 1000.6
#     destino = 102
#     valor_frete = cota_frete.calcula_frete(altura, largura, profundidade, embalagem, peso, distancia, fator, destino)
#     assert valor_frete == 30258.144000000004