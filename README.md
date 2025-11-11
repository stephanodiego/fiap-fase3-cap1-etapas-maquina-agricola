
# Capítulo 1 - etapas de uma máquina agrícola

## Descrição do projeto
Este projeto faz parte da Fase 3 do curso de Inteligência Artificial da FIAP, com o objetivo de importar e consultar dados de sensores agrícolas em um banco de dados Oracle.

Foram utilizados dados simulados coletados na Fase 2 (Campo da Inovação), referentes a sensores de solo, temperatura, umidade e irrigação.  
A tabela criada no Oracle foi denominada **TABELASENSORES**.

## Integrante
- Stephano Diego de Souza – RM566890

## Consultas SQL utilizadas

```sql
-- Exibe todos os registros
SELECT * FROM TABELASENSORES;

-- Média da umidade do solo
SELECT AVG(soil_moisture) AS media_umidade FROM TABELASENSORES;

-- Regiões com temperatura acima de 30°C
SELECT region, temperature FROM TABELASENSORES WHERE temperature > 30;

-- Quantidade de fazendas por tipo de irrigação
SELECT irrigation_type, COUNT(*) AS total FROM TABELASENSORES GROUP BY irrigation_type;
```

## Prints do SQL Developer
Os prints devem ser adicionados na pasta `imagens/` mostrando:
- Conexão criada com sucesso
- Tabela importada
- Consultas executadas e resultados

## Estrutura do repositório
```
/fase3/
 └── cap1_etapas_maquina_agricola/
      ├── dados/sensores_fase2.csv
      ├── src/importar_dados.py
      ├── imagens/
      ├── relatorio.md
      └── README.md
```

## Vídeo demonstrativo
Gravar um vídeo de até 5 minutos demonstrando:
1. A tabela `TABELASENSORES` no Oracle SQL Developer  
2. Execução das consultas SQL  
3. Estrutura do repositório GitHub  

**Link do vídeo (não listado no YouTube):**  
[https://youtu.be/d4zjIefnAZo](https://youtu.be/d4zjIefnAZo)

---

**Autor:** Stephano Diego de Souza – RM566890  
**Disciplina:** Inteligência Artificial – FIAP  
