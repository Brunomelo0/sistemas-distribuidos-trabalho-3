import os
import sys

from api_servico import ApiServico


def cabecalho(titulo):
    print()
    print(f"=== {titulo} ===")


def descrever_aluno(a):
    return f"{a['tipo']}[id={a['id']}, nome={a['nome']}, matricula={a['matricula']}]"


def main():
    base_url = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("SERVIDOR_URL", "http://localhost:8080")
    api = ApiServico(base_url)
    print(f"[cliente-python] conectado em {base_url}")

    try:
        cabecalho('1) criar_departamento("DComp - Computacao")')
        d_comp = api.criar_departamento("DComp - Computacao")
        print(f"    -> retorno: {d_comp['id']} ({d_comp['nome']})")

        cabecalho('2) criar_curso("Ciencia da Computacao", DComp)')
        cc = api.criar_curso(d_comp["id"], "Ciencia da Computacao")
        print(f"    -> retorno: {cc['id']} ({cc['nomeCurso']})")

        cabecalho('3) criar_curso("Sistemas de Informacao", DComp)')
        si = api.criar_curso(d_comp["id"], "Sistemas de Informacao")
        print(f"    -> retorno: {si['id']} ({si['nomeCurso']})")

        cabecalho("4) matricular_aluno(AlunoGraduacao Ana, CC)")
        ana = {"tipo": "AlunoGraduacao", "id": 1, "nome": "Ana Silva", "matricula": "2024001"}
        print(f"    aluno (cliente): {descrever_aluno(ana)}")
        api.matricular_aluno(cc["id"], ana)

        cabecalho("5) matricular_aluno(AlunoIC Bruno, CC)")
        bruno = {"tipo": "AlunoIC", "id": 2, "nome": "Bruno Costa", "matricula": "2024002", "diasTrabalhados": 20, "valorBolsa": 700.0}
        print(f"    aluno (cliente): {descrever_aluno(bruno)}")
        api.matricular_aluno(cc["id"], bruno)

        cabecalho("6) matricular_aluno(AlunoPosGraduacao Carla, SI)")
        carla = {"tipo": "AlunoPosGraduacao", "id": 3, "nome": "Carla Lima", "matricula": "2024003", "diasTrabalhados": 30, "valorBolsa": 2200.0}
        print(f"    aluna (cliente): {descrever_aluno(carla)}")
        api.matricular_aluno(si["id"], carla)

        cabecalho("7) emitir_folha_pagamento(Bruno)")
        folha_bruno = api.emitir_folha_pagamento(bruno)
        print(f"    -> retorno: R$ {folha_bruno['pagamento']:.2f}")

        cabecalho("8) emitir_folha_pagamento(Carla)")
        folha_carla = api.emitir_folha_pagamento(carla)
        print(f"    -> retorno: R$ {folha_carla['pagamento']:.2f}")

        cabecalho("9) listar_alunos_curso(CC)")
        for a in api.listar_alunos_curso(cc["id"]):
            print(f"    - {descrever_aluno(a)}")

        cabecalho("10) listar_cursos_departamento(DComp)")
        for c in api.listar_cursos_departamento(d_comp["id"]):
            print(f"    - {c['nomeCurso']}")

        cabecalho("11) emitir_folha_pagamento(Ana) -- caso de erro esperado")
        try:
            api.emitir_folha_pagamento(ana)
            print("    !! deveria ter falhado")
        except RuntimeError as e:
            print(f"    -> erro recebido do servidor: {e}")

        print()
        print("[cliente-python] Cenarios concluidos.")
    except Exception as e:
        print(f"[cliente-python] Falha: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
