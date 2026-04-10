from pathlib import Path
import shutil

# Esse script apenas move de uma pasta para outra conforme os paths definidos nas variáveis abaixo:
pasta_origem = Path(r"") 
pasta_destino = Path(r"")

if pasta_origem.exists():
    print("A pasta de origem foi encontrada.")
else:
    print("A pasta de origem não foi encontrada.")
    raise SystemExit()

modo_teste = True # True para rodar com o modo teste ativo e False inativo
limite_testes = 3
total_movidas = 0
total_ignoradas = 0
total_sem_obsoletos = 0

if modo_teste:
    print(f"Modo teste ativado. Limite de movimentações: {limite_testes}")
else:
    print("Modo completo ativado. Todas as pastas obsoletas encontradas serão movidas.")

for item in pasta_origem.iterdir():
    if item.is_dir():
#       print(f"Entrando na pasta: {item.name}")

        pastas_obsoletas = []

        for caminho_encontrado in item.rglob("*"): 
            nome_encontrado = caminho_encontrado.name.strip().lower()

            if caminho_encontrado.is_dir() and nome_encontrado.startswith("obsoleto"):
                pastas_obsoletas.append(caminho_encontrado)

        if not pastas_obsoletas:
            total_sem_obsoletos += 1
        
        for pasta_obsoleta in pastas_obsoletas:
            caminho_relativo = pasta_obsoleta.relative_to(item)
            destino_final = pasta_destino / item.name / caminho_relativo

            print("Pasta OBSOLETO encontrada.")
            print("Movendo de:")
            print(pasta_obsoleta)
            print("Para:")
            print(destino_final)

            destino_final.parent.mkdir(parents= True, exist_ok=True)

            if destino_final.exists():
                print("Destino já existe. Esta pasta será ignorada.")
                total_ignoradas += 1
                continue
            
            shutil.move(pasta_obsoleta, destino_final)
            total_movidas += 1
            print("Pasta OBSOLETO movida com sucesso.")

            if modo_teste and total_movidas >= limite_testes:
                break

    if modo_teste and total_movidas >= limite_testes:
        break

print()
print("Resumo final:")
print(f"Total de pastas movidas: {total_movidas}")
print(f"Total de pastas ignoradas: {total_ignoradas}")
print(f"Total de pastas sem obsoletos: {total_sem_obsoletos}")