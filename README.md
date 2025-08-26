# 🚀 Organizador Automático de Arquivos

## 📄 Descrição
Este é um script em Python que automatiza a organização de arquivos em um ambiente corporativo simulado. Ele monitora um diretório de "Entrada" e move cada arquivo para uma pasta de departamento correspondente (Vendas, RH, Financeiro, etc.) com base em palavras-chave presentes no nome do arquivo. Arquivos que não correspondem a nenhuma regra são movidos para uma pasta "Revisar" para análise manual.

Este projeto foi desenvolvido como parte dos meus estudos em Python, com foco em automação de tarefas, manipulação de arquivos e lógica de programação.

## ✨ Funcionalidades
- Classificação de arquivos com base em palavras-chave customizáveis.
- Estrutura de pastas departamentais (Vendas, RH, Financeiro, etc.).
- Movimentação automática de arquivos para as pastas corretas.
- Pasta "Revisar" para arquivos não classificados.

## 🛠️ Tecnologias Utilizadas
- Python 3
- Bibliotecas Padrão: `os`, `shutil`

## ⚙️ Como Usar
1.  **Clone este repositório:**
    ```bash
    # Substitua pela URL do seu repositório depois de criá-lo
    git clone [https://github.com/lipess5/organizador-de-arquivos.git]

2.  **Crie a estrutura de pastas** na raiz do projeto, conforme o script espera:
    - `/Entrada`
    - `/Financeiro`
    - `/Juridico`
    - `/Marketing`
    - `/RH`
    - `/TI`
    - `/Vendas`
    - `/Revisar`

3.  **Adicione seus arquivos** a serem organizados dentro da pasta `/Entrada`.

4.  **Execute o script** através de um terminal na pasta raiz do projeto:
    ```
    python organizador.py
    ```

    ## 📄 Licença

    Este projeto está sob a licença Licença MIT - veja o arquivo LICENSE para detalhes.