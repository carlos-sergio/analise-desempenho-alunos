# Análise de Desempenho de Alunos

## Contexto
Como professor de informática, eu precisava identificar rapidamente quais alunos estavam em risco de reprovação, cruzando notas e frequência, em vez de conferir planilhas manualmente linha por linha.

## Problema
Planilhas de notas costumam ter valores ausentes (aluno faltou à avaliação), médias calculadas à mão e nenhuma visão consolidada por turma. Isso atrasa a intervenção pedagógica justamente com quem mais precisa.

## Solução
Script em Python que:
1. Lê um CSV com aluno, turma, três notas e frequência;
2. Trata notas ausentes sem distorcer a média;
3. Calcula a média de cada aluno e classifica em **Bom desempenho**, **Atenção** ou **Em risco**, cruzando média e frequência;
4. Gera um relatório no terminal com média geral, média por turma e lista de alunos em risco;
5. Salva dois gráficos: distribuição das médias e dispersão frequência × média.

## Tecnologias
- Python 3
- Pandas (leitura, limpeza e agrupamento de dados)
- Matplotlib (visualização)

## Minha participação
Concepção do problema a partir da prática docente, definição das regras de classificação, implementação completa do script e validação com dados de turmas reais (anonimizados no arquivo de exemplo).

## Resultados
- Identificação imediata dos alunos em risco, ordenados pela média;
- Visão comparativa entre turmas em segundos;
- Gráficos prontos para reuniões pedagógicas e conselhos de classe.

## Como executar
```bash
pip install pandas matplotlib
python analise.py
```
O arquivo `alunos.csv` de exemplo acompanha o projeto; basta substituí-lo pela planilha da turma, mantendo as colunas.
