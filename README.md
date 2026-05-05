# Data Pipeline - Titanic

## 📌 Descrição
Este projeto implementa um pipeline de limpeza e transformação de dados utilizando o dataset Titanic.

O objetivo é simular problemas reais de qualidade de dados encontrados em ambientes de produção, como:
- valores ausentes
- inconsistências em dados categóricos
- necessidade de padronização

---

## ⚙️ Funcionalidades
- Tratamento de valores nulos (Age, Embarked, Cabin, Fare)
- Encoding de variáveis categóricas (Sex)
- Pipeline modular e reutilizável
- Execução via linha de comando (CLI)
- Testes automatizados com pytest

---

## 📦 Instalação

Clone o repositório:

git clone https://github.com/robertrossi/data-pipeline-titanic.git
cd data-pipeline-titanic

Crie e ative um ambiente virtual (opcional, recomendado):

python -m venv venv
venv\Scripts\activate

Instale as dependências:

pip install -r requirements.txt

---

## ▶️ Como executar o pipeline

python src/pipeline.py --input data/raw/train.csv --output data/processed/output.csv

O pipeline irá:
1. Ler os dados brutos
2. Aplicar limpeza e transformação
3. Salvar os dados processados

---

## 🧪 Como rodar os testes

pytest

---

## 🧠 Tecnologias utilizadas
- Python
- Pandas
- Pytest

---

## 📁 Estrutura do projeto

data_pipeline_titanic/
│
├── data/
│   ├── raw/              # dados brutos
│   ├── processed/        # dados tratados
│
├── src/
│   ├── cleaning.py       # funções de limpeza
│   ├── pipeline.py       # execução do pipeline
│   ├── __init__.py
│
├── tests/
│   ├── test_cleaning.py  # testes automatizados
│
├── requirements.txt
├── README.md

---

## 🔍 Exemplo de transformação

Antes:
- Age com valores nulos
- Cabin com muitos valores ausentes
- Sex como string

Depois:
- Age preenchido com mediana
- Cabin preenchido com "Unknown"
- Sex convertido para numérico (0/1)

---

## 🚀 Próximos passos
- Adicionar validação de dados mais robusta
- Implementar logging estruturado
- Salvar dados em banco (SQLite/PostgreSQL)
- Orquestrar pipeline (ex: Airflow)

---

## 💡 Motivação
Este projeto foi desenvolvido como parte de um portfólio de ciência de dados com foco em boas práticas de engenharia, incluindo modularização, testes e reprodutibilidade.

---

## 📫 Contato
Caso queira trocar ideias ou dar feedback, fique à vontade para entrar em contato!