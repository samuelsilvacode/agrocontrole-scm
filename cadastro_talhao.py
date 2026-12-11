talhoes = []


def cadastrar_talhao(nome, area_ha, cultura):
    talhao = {"nome": nome, "area_ha": area_ha, "cultura": cultura}
    talhoes.append(talhao)
    return talhao


def area_total():
    return sum(t["area_ha"] for t in talhoes)


if __name__ == "__main__":
    cadastrar_talhao("Talhão 1", 12.5, "Soja")
    cadastrar_talhao("Talhão 2", 8.0, "Milho")
    print("Talhões cadastrados:", len(talhoes))
    print("Área total:", area_total(), "ha")
