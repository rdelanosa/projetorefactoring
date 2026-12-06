# 🍎 Projeto Final — Pipeline de Dados com Observer Pattern

> Pipeline ETL em Python que notifica clientes interessados quando um novo modelo de iPhone chega ao estoque, utilizando o **Observer Pattern**.

| | |
|---|---|
| **Disciplina** | Linguagens de Programação |
| **Linguagem** | Python 3 |
| **Dependência** | pandas >= 2.0.0 |

---

## Sumário

- [Objetivo](#objetivo)
- [Cenário de Negócio](#cenário-de-negócio)
- [Estrutura do Projeto](#estrutura-do-projeto)
- [Instalação no Windows](#instalação-no-windows)
- [Executar o Projeto](#executar-o-projeto)
- [Fluxo da Pipeline](#fluxo-da-pipeline)
- [Exemplo de Saída](#exemplo-de-saída)
- [Log Gerado](#log-gerado)
- [Versionamento de Dados com DVC](#versionamento-de-dados-com-dvc)
- [Hooks de Qualidade (pre-commit)](#hooks-de-qualidade-pre-commit)
- [Padrões Utilizados](#padrões-utilizados)
- [Autor](#autor)

---

## Objetivo

Implementar uma pipeline de dados utilizando:

- Programação Orientada a Objetos
- Observer Pattern
- Decorators
- Tratamento de Exceções
- Logging
- Modularização
- Pipeline ETL

---

## Cenário de Negócio

Uma loja especializada em produtos Apple deseja notificar seus clientes quando um novo modelo de iPhone chegar ao estoque.

| | Sem o Observer | Com o Observer |
|---|---|---|
| **Consulta** | Clientes consultam a loja diariamente | Clientes interessados se inscrevem |
| **Notificação** | A loja envia e-mails para todos os clientes | Apenas os inscritos recebem notificações |

---

## Estrutura do Projeto

```text
projetorefactoring/
├── data/
│   ├── clientes.csv        # entrada (10.000 registros, versionada no Git)
│   ├── stage.csv           # gerado pela Extração
│   └── output.csv          # gerado pela Transformação
├── logs/
│   └── execucao.log        # gerado a cada execução
├── src/
│   ├── main.py             # ponto de entrada
│   ├── config.py           # caminhos e constantes
│   ├── pipeline.py         # orquestrador das tarefas
│   ├── task.py             # classe abstrata Task
│   ├── tasks/
│   │   ├── extrair.py
│   │   ├── transformar.py
│   │   └── carregar.py
│   ├── observer/
│   │   ├── observer.py     # interface Observer
│   │   ├── cliente.py      # Observer concreto
│   │   └── produto_apple.py  # Subject
│   └── utils/
│       ├── decorators.py   # @medir_tempo
│       └── logger.py
├── dvc.yaml                # controle de versão dos dados (etapas da pipeline)
├── dvc.lock                # gerado pelo DVC a cada "dvc repro"
├── .pre-commit-config.yaml # hooks de qualidade executados a cada commit
├── .gitignore
├── README.md
└── requirements.txt
```

---

## Instalação no Windows

### Baixar o projeto

```cmd
git clone https://github.com/rdelanosa/projetorefactoring
cd projetorefactoring
```

### 1. Criar ambiente virtual

```cmd
python -m venv venv
ou
py -m venv venv
```

### 2. Ativar ambiente virtual

```cmd
venv\Scripts\activate.bat
```

### 3. Instalar dependências

Entre na pasta do projeto:

```cmd
cd D:\Prog_Eng_Dados\projetorefactoring
```

Execute:

```cmd
pip install -r requirements.txt
ou
py -m pip install -r requirements.txt
```

---

## Executar o Projeto

Entre na pasta do projeto:

```cmd
cd D:\Prog_Eng_Dados\projetorefactoring
```

Execute:

```cmd
python src\main.py
ou
py src\main.py
```

> **Nota:** os caminhos dos arquivos são calculados a partir de `src/config.py`, então a execução funciona de qualquer pasta. O arquivo `data/clientes.csv` precisa existir antes de rodar.

---

## Fluxo da Pipeline

```text
Extração  →  Transformação  →  Carga
```

A pipeline é interrompida na primeira tarefa que falhar, e o erro é registrado no log.

### 1. Extração

- Lê `data/clientes.csv` (UTF-8)
- Valida que o dataset possui **pelo menos 10.000 registros**
- Grava `data/stage.csv`

### 2. Transformação

- Remoção de duplicidades (mesmo e-mail e mesmo produto)
- Filtragem de produtos Apple
- Grava `data/output.csv`

### 3. Carga

- Criação do **Subject** (`ProdutoApple`)
- Inscrição dos clientes (**Observers**)
- Notificação utilizando Observer

---

## Exemplo de Saída

```text
Executando tarefa: Extrair
Total de registros lidos: 10000
Tarefa Extrair finalizada com sucesso.
Executando tarefa: Transformar
Registros: 10000 -> 6108 após remover duplicidades e filtrar produtos.
Tarefa Transformar finalizada com sucesso.
Executando tarefa: Carregar

✅ Produto disponível: Apple iPhone 17 Pro Max

📱 Notificação enviada para Cristina Cardoso Dantas (cristinacd1@gmail.com) sobre o produto Apple iPhone 17 Pro Max
📱 Notificação enviada para André Dias (andred@gmail.com) sobre o produto Apple iPhone 17 Pro Max
...

Tarefa Carregar finalizada com sucesso.
```

---

## Log Gerado

Arquivo:

```text
logs/execucao.log
```

Exemplo:

```text
2026-11-29 19:25:21,084 - INFO - Extrair: OK - 0.0299s
2026-11-29 19:25:21,111 - INFO - Transformar: OK - 0.0264s
2026-11-29 19:25:21,118 - INFO - Carregar: OK - 0.0071s
```

---

## Versionamento de Dados com DVC

O arquivo `dvc.yaml` transforma cada tarefa da pipeline em uma **etapa do DVC**. O DVC guarda o hash dos dados e do código de cada etapa e só reexecuta o que mudou.

| Etapa | Comando | Entrada | Saída |
|---|---|---|---|
| `extrair` | `python src/main.py extrair` | `data/clientes.csv` | `data/stage.csv` |
| `transformar` | `python src/main.py transformar` | `data/stage.csv` | `data/output.csv` |
| `carregar` | `python src/main.py carregar` | `data/output.csv` | notificações (Observer) |

> `python src/main.py` sem argumentos continua executando a pipeline completa.

### Configuração (uma vez por clone)

Instale as ferramentas:

```cmd
pip install dvc pre-commit
ou
py -m pip install dvc pre-commit
```

Inicialize o Git e o DVC:

```cmd
git init
dvc init
```

O arquivo de entrada `data/clientes.csv` fica no Git. Os arquivos gerados pela pipeline (`stage.csv` e `output.csv`) são controlados pelo DVC e ficam fora do Git (`data/.gitignore`).

### Uso

```cmd
dvc repro      # executa apenas as etapas desatualizadas
dvc dag        # mostra o grafo das etapas
dvc status     # mostra o que mudou
```

Saída esperada do `dvc dag`:

```text
+---------+
| extrair |
+---------+
            *
+-------------+
| transformar |
+-------------+
            *
+----------+
| carregar |
+----------+
```

Versione os metadados no Git:

```cmd
git add dvc.yaml dvc.lock data/.gitignore .dvc .dvcignore
git commit -m "Versiona pipeline com DVC"
```

### Armazenamento remoto (opcional)

Para guardar os dados fora do repositório (pasta compartilhada, nuvem etc.):

```cmd
dvc remote add -d armazenamento D:\dvc-storage
dvc push       # envia os dados
dvc pull       # recupera os dados em outro clone
```

---

## Hooks de Qualidade (pre-commit)

O arquivo `.pre-commit-config.yaml` executa verificações automáticas a cada `git commit`.

| Hook | O que faz |
|---|---|
| `trailing-whitespace` | remove espaços no fim das linhas |
| `end-of-file-fixer` | garante uma quebra de linha no fim do arquivo |
| `check-yaml` | valida a sintaxe dos arquivos `.yaml` (inclui o `dvc.yaml`) |
| `check-merge-conflict` | bloqueia commit com marcadores de conflito |
| `check-added-large-files` | bloqueia arquivos maiores que 1 MB |
| `ruff-check` | lint do Python: erros de sintaxe, imports e variáveis não usados |
| `dados-via-dvc` | impede o commit de `stage.csv` e `output.csv` (gerados pela pipeline) no Git |

Os arquivos de `data/` e `logs/` são ignorados pelos hooks de formatação.

### Instalação (uma vez por clone)

```cmd
pre-commit install
```

### Executar manualmente em todos os arquivos

```cmd
pre-commit run --all-files
```

> **Nota:** quando um hook corrige arquivos automaticamente, o commit é interrompido. Basta executar `git add .` e fazer o commit novamente.

---

## Padrões Utilizados

### Observer Pattern

| Papel | Classe |
|---|---|
| **Subject** | `ProdutoApple` |
| **Observer** | `Cliente` |

### Decorator

Utilizado para registrar o tempo de execução de cada tarefa:

```python
@medir_tempo("Extrair")
def execute(self):
    ...
```

---

## Autor - Régis Delano

Projeto acadêmico desenvolvido para avaliação da disciplina de **Linguagens de Programação do Curso de Eng. de Dados da Unifor - Prof. Alex Lima** usando o padrão OBSERVER disponivel no site: https://refactoring.guru/design-patterns/observer
