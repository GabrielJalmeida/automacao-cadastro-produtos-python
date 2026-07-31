# 🤖 Automação de Cadastro de Produtos — Python + PyAutoGUI

Projeto de automação de processos desenvolvido em **Python**, com o objetivo de automatizar o cadastro de produtos em um sistema web a partir de uma base de dados em formato CSV.

O projeto simula uma situação comum dentro de empresas: uma grande quantidade de informações precisa ser cadastrada manualmente em um sistema, tornando o processo repetitivo, demorado e sujeito a erros humanos.

Durante o desenvolvimento, foi criada uma automação capaz de abrir o navegador, acessar o sistema, realizar login, carregar uma base de produtos e preencher automaticamente os campos de cadastro, utilizando interação com mouse e teclado através da biblioteca **PyAutoGUI**.

A solução aplica conceitos de automação de tarefas, manipulação de dados e integração entre uma base estruturada e uma aplicação externa, seguindo um fluxo semelhante ao utilizado em processos de RPA (**Robotic Process Automation**).

Este projeto faz parte da minha evolução na área de tecnologia, explorando Python aplicado a problemas reais de produtividade e automação de processos.

---

## 🖼️ Preview do Projeto

![Automação de Cadastro](imagens/automacao.gif)

---

# 🎯 Objetivo

Automatizar o processo de cadastro de produtos em um sistema web, eliminando a necessidade de preenchimento manual de cada registro.

O objetivo principal foi desenvolver uma solução capaz de:

* Abrir automaticamente o navegador
* Acessar o sistema de cadastro
* Realizar login
* Ler informações de uma base de dados
* Preencher os campos automaticamente
* Enviar os registros para o sistema

A automação reduz o tempo gasto em tarefas repetitivas e demonstra como Python pode ser utilizado para otimizar processos operacionais.

---

# 🗂️ Estrutura da base de dados

A automação utiliza um arquivo:

`produtos.csv`

Com informações dos produtos que serão cadastrados no sistema.

Principais campos utilizados:

| Campo            | Descrição                       |
| ---------------- | ------------------------------- |
| `codigo`         | Código identificador do produto |
| `marca`          | Marca do produto                |
| `tipo`           | Tipo do produto                 |
| `categoria`      | Categoria do produto            |
| `preco_unitario` | Valor de venda do produto       |
| `custo`          | Custo do produto                |
| `obs`            | Observações adicionais          |

---

# ⚙️ Funcionamento da automação

O processo foi dividido em etapas para organizar o fluxo da automação.

## 🌐 Abertura e acesso ao sistema

A primeira etapa realiza:

* Abertura do navegador Microsoft Edge
* Acesso ao endereço do sistema
* Aguardo do carregamento da página

---

## 🔐 Processo de login

A automação realiza o preenchimento automático das credenciais:

* Usuário
* Senha
* Confirmação de acesso

Utilizando comandos de teclado através do PyAutoGUI.

---

## 📄 Leitura da base de produtos

Após o acesso ao sistema, o arquivo CSV é carregado utilizando a biblioteca Pandas.

Exemplo do fluxo:

```
Arquivo CSV
      ↓
Pandas
      ↓
Leitura dos registros
      ↓
Preenchimento automático
```

---

## 🖱️ Cadastro automático dos produtos

Para cada linha da base de dados, a automação:

* Seleciona os campos do formulário
* Insere o código do produto
* Preenche marca e categoria
* Adiciona valores de preço e custo
* Insere observações quando disponíveis
* Envia o cadastro

Todo o processo é realizado automaticamente sem necessidade de intervenção manual.

---

# 🧠 Tratamentos aplicados

Durante o desenvolvimento foram aplicados alguns cuidados para melhorar a execução:

### ⏱️ Controle de velocidade

Foi utilizado controle de pausas entre ações para evitar que o sistema recebesse comandos antes do carregamento completo.

### 🛡️ Segurança da automação

O PyAutoGUI possui mecanismo de segurança **FailSafe**, permitindo interromper a execução movimentando o mouse para o canto superior esquerdo da tela.

### 🔎 Tratamento de valores vazios

Campos sem informação foram verificados antes do preenchimento, evitando inserir valores inválidos no sistema.

---

# 🛠️ Técnicas e recursos utilizados

* Python
* PyAutoGUI
* Pandas
* Manipulação de arquivos CSV
* Automação de mouse e teclado
* Automação de processos repetitivos
* Controle de fluxo com loops
* Leitura e processamento de dados
* RPA (Robotic Process Automation)

---

# 🎥 Demonstração

Assista ao funcionamento completo da automação:

https://youtu.be/8ZJDE36UZGQ

---

# 📁 Estrutura do repositório

```
├── README.md
├── codigo.py
├── produtos.csv
└── imagens/
    └── automacao.gif
```

---

# 🚀 Como executar

1. Clone ou baixe o repositório

2. Instale as dependências:

```bash
pip install pyautogui pandas
```

3. Ajuste o caminho do arquivo `produtos.csv`

4. Execute o arquivo:

```bash
python codigo.py
```

5. Aguarde a automação realizar o processo automaticamente.

---

# 📌 Observações

Por utilizar automação baseada em interface gráfica, o funcionamento depende de alguns fatores:

* Resolução da tela
* Posição dos elementos na página
* Tempo de carregamento do sistema
* Alterações no layout da aplicação

Em ambientes profissionais, esse tipo de automação pode ser evoluído utilizando APIs, Selenium, Playwright ou ferramentas específicas de RPA.

---

# 👤 Sobre mim

Estou em transição de carreira para a área de tecnologia, buscando desenvolver projetos práticos envolvendo dados, automação e desenvolvimento.

Este projeto representa uma etapa importante do meu aprendizado, aplicando Python para resolver um problema real: reduzir tarefas repetitivas e aumentar a eficiência de processos.

Meu objetivo é continuar evoluindo em análise de dados, automação e desenvolvimento, criando soluções cada vez mais completas.

* LinkedIn: [linkedin.com/in/gabriel-almeida-258453364](https://www.linkedin.com/in/gabriel-almeida-258453364)
* GitHub: [github.com/GabrielJalmeida](https://github.com/GabrielJalmeida)
