# =================================================================
# SISTEMA DE CONTROLE DE ESTOQUE - ALMOXARIFADO
# Disciplina: Engenharia de Software
# Aluno: Gabriel Freire de Santana
# RU: 5277126
# =================================================================

import datetime

# Dicionário para armazenar o estoque (Simula um banco de dados)
# Chave: Nome do Produto | Valor: Quantidade em estoque
estoque = {
    "Cabo de Rede": 50,
    "Teclado USB": 10,
    "Monitor 24p": 5
}

def cadastrar_produto():
    """Permite incluir um novo produto no sistema com saldo inicial zero."""
    print("\n--- CADASTRO DE NOVO PRODUTO ---")
    nome = input("Digite o nome do novo produto: ").strip()
    if nome in estoque:
        print("Aviso: Produto já cadastrado no sistema.")
    else:
        estoque[nome] = 0
        print(f"Sucesso: Produto '{nome}' cadastrado com saldo 0.")

def registrar_entrada():
    """Registra a entrada de itens e atualiza o saldo (RF01, RF02, RF03)."""
    print("\n--- ENTRADA DE MATERIAL ---")
    produto = input("Nome do produto: ").strip()
    
    if produto in estoque:
        try:
            quantidade = int(input(f"Quantidade recebida de '{produto}': "))
            if quantidade > 0:
                data = input("Data da entrada (DD/MM/AAAA) ou pressione Enter para hoje: ")
                if not data:
                    data = datetime.date.today().strftime("%d/%m/%Y")
                
                # Atualização automática do estoque
                estoque[produto] += quantidade
                print(f"CONFIRMADO: Entrada de {quantidade} unidades. Novo saldo: {estoque[produto]} (Data: {data})")
            else:
                print("Erro: A quantidade deve ser maior que zero.")
        except ValueError:
            print("Erro: Digite um número inteiro válido para a quantidade.")
    else:
        print("Erro: Produto não encontrado. Cadastre o produto antes de dar entrada.")

def registrar_saida():
    """Registra a saída com validação de saldo e identificação do responsável (RF04, RF05, RF06)."""
    print("\n--- SAÍDA DE MATERIAL ---")
    produto = input("Nome do produto: ").strip()
    
    if produto in estoque:
        try:
            quantidade = int(input(f"Quantidade para retirada: "))
            
            # Validação de integridade: impede saldo negativo (RNF03 / RF05)
            if quantidade <= estoque[produto]:
                responsavel = input("Nome do responsável pela retirada: ").strip()
                if responsavel:
                    data = datetime.date.today().strftime("%d/%m/%Y")
                    estoque[produto] -= quantidade
                    print(f"CONFIRMADO: Saída de {quantidade} unidades para {responsavel} em {data}.")
                    print(f"Saldo atual de '{produto}': {estoque[produto]}")
                else:
                    print("Erro: É obrigatório informar o nome do responsável.")
            else:
                print(f"ALERTA: Saldo insuficiente! Estoque atual de '{produto}' é {estoque[produto]}.")
        except ValueError:
            print("Erro: Digite um número inteiro válido.")
    else:
        print("Erro: Produto não encontrado.")

def mostrar_estoque():
    """Exibe o relatório atual de todos os itens cadastrados."""
    print("\n=== RELATÓRIO DE ESTOQUE ATUAL ===")
    print(f"{'PRODUTO':<20} | {'QUANTIDADE':<10}")
    print("-" * 35)
    for produto, qtd in estoque.items():
        print(f"{produto:<20} | {qtd:<10}")

def menu_principal():
    """Interface intuitiva via terminal para o usuário (RNF04)."""
    while True:
        print("\n================================")
        print("   SISTEMA DE ALMOXARIFADO")
        print("================================")
        print("1. Cadastrar Novo Produto")
        print("2. Registrar Entrada de Estoque")
        print("3. Registrar Saída de Estoque")
        print("4. Ver Relatório de Estoque")
        print("5. Sair")
        
        opcao = input("\nEscolha uma opção (1-5): ")
        
        if opcao == '1':
            cadastrar_produto()
        elif opcao == '2':
            registrar_entrada()
        elif opcao == '3':
            registrar_saida()
        elif opcao == '4':
            mostrar_estoque()
        elif opcao == '5':
            print("Encerrando o sistema...")
            break
        else:
            print("Opção inválida! Tente novamente.")

# Ponto de entrada do programa
if __name__ == "__main__":
    menu_principal()