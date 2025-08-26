import os
import shutil

caminho = os.path.dirname(__file__)

pasta_entrada = os.path.join(caminho, "Entrada")
pasta_financeiro = os.path.join(caminho, "Financeiro")
pasta_juridico = os.path.join(caminho, "Juridico")
pasta_marketing = os.path.join(caminho, "Marketing")
pasta_revisar = os.path.join(caminho, "Revisar")
pasta_rh = os.path.join(caminho, "RH")
pasta_ti = os.path.join(caminho, "TI")
pasta_vendas = os.path.join(caminho, "Vendas")

regras = {
        "Financeiro": ["nota", "fiscal", "pagamento", "fatura","recibo","planilha","financeiro"],
        "Juridico": ["juridico", "contrato", "lei", "advogado","processo","legal"],
        "Marketing": ["marketing", "campanha", "anuncio", "divulgacao","logo"],
        "RH": ["rh", "curriculo", "candidato", "recrutamento","pessoal","vaga"],
        "TI": ["tecnologia", "sistema", "suporte", "software","hardware","relatorio"],
        "Vendas": ["venda", "comercial", "cliente", "proposta","apresentacao"],
    }

lista_arquivos = os.listdir(pasta_entrada)

for nome_arquivos in lista_arquivos:
    destino_Encontrado = False

    for departamento,palavras_chaves in regras.items():
        for palavra in palavras_chaves:
            if palavra in nome_arquivos.lower():
                caminho_Origem = os.path.join(pasta_entrada, nome_arquivos)
                caminho_Destino = os.path.join(caminho,departamento)

                shutil.move(caminho_Origem,caminho_Destino)
                print(f"Arquivo: {nome_arquivos} foi movido de {caminho_Origem} para {caminho_Destino} com sucesso")

                destino_Encontrado = True
                break
        if destino_Encontrado:
            break

    if not destino_Encontrado:
        caminho_Origem = os.path.join(pasta_entrada, nome_arquivos)
        caminho_Destino = pasta_revisar
        shutil.move(caminho_Origem, caminho_Destino) 
        print(f"Arquivo {nome_arquivos} não classificado. Movido para pasta Revisar!")
       

        
        
