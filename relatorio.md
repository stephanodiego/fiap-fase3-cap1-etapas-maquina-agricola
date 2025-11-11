
# Relatório técnico - capítulo 1: etapas de uma máquina agrícola

## 1. Objetivo
Documentar o processo de importação e consulta de dados agrícolas no Oracle SQL Developer utilizando a base de sensores da Fase 2.

## 2. Ferramentas utilizadas
- Oracle SQL Developer  
- Python 3.x  
- CSV com dados de sensores (`sensores_fase2.csv`)  
- Sistema operacional: macOS / Windows  

## 3. Procedimento realizado

### 3.1. Criação da conexão no Oracle
- Nome da conexão: FIAP  
- Usuário: RM566890  
- Senha: 291287  
- Host: oracle.fiap.com.br  
- Porta: 1521  
- SID: ORCL  

**Print 1:** Tela de conexão bem-sucedida (coloque aqui).

### 3.2. Importação dos dados
1. Clicar com o botão direito em *Tabelas (Filtrado)* → *Importar Dados*  
2. Selecionar o arquivo `sensores_fase2.csv`  
3. Nomear a tabela como **TABELASENSORES**  
4. Avançar até concluir a importação.

**Print 2:** Tela de importação concluída.  
**Print 3:** Visualização da tabela criada.

### 3.3. Consultas SQL executadas

```sql
SELECT * FROM TABELASENSORES;
SELECT AVG(soil_moisture) AS media_umidade FROM TABELASENSORES;
SELECT region, temperature FROM TABELASENSORES WHERE temperature > 30;
SELECT irrigation_type, COUNT(*) AS total FROM TABELASENSORES GROUP BY irrigation_type;
```

**Print 4:** Resultados do SELECT * FROM  
**Print 5:** Resultados da média de umidade  
**Print 6:** Resultados por tipo de irrigação

### 3.4. Observações
Os dados foram carregados corretamente e as consultas retornaram valores consistentes, confirmando o funcionamento do banco Oracle hospedado na FIAP.

## 4. Estrutura do repositório
```
fase3/
 └── cap1_etapas_maquina_agricola/
      ├── dados/sensores_fase2.csv
      ├── src/importar_dados.py
      ├── imagens/
      ├── relatorio.md
      └── README.md
```

## 5. Conclusão
O processo de importação e consulta foi realizado com sucesso.  
A tabela `TABELASENSORES` foi populada e testada com consultas básicas de agregação e filtragem.  
Esse exercício consolida o entendimento sobre integração de dados agrícolas com sistemas de banco de dados relacionais.

---

**Autor:** Stephano Diego de Souza – RM566890  
**Disciplina:** Inteligência Artificial – FIAP  
