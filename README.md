# Organização de Arquivos Obsoletos

## Descrição
Este script tem como objetivo a movimentação em massa de arquivos obsoletos do servidor interno para uma pasta separada, acessível apenas pela equipe de engenharia.

Com isso, elimina-se o risco de utilização indevida desses arquivos no processo de desenvolvimento e produção de produtos.

## Objetivo
- Centralizar arquivos obsoletos
- Restringir o acesso apenas à engenharia
- Evitar uso acidental em projetos ativos
- Melhorar a organização do servidor

## Funcionamento
O script realiza:
1. Identificação dos arquivos considerados obsoletos
2. Movimentação desses arquivos para um diretório específico

## Como usar
1. Configure os caminhos de origem e destino no script
2. Execute o script no servidor