import calculos as cl 

# Menu Principal
class SuperCalculadora:

    def __init__(self):
        # Mapeamento das opções: Chave -> (Descrição, Função a ser chamada)
        self.opcoes = {
            "1": ("Super Calculadora", lambda: cl.SuperCalculadora().executar()),
            "0": ("Sair do Programa", lambda: "Programa Encerrado.")
        }
    
    def exibir_menu(self):
        """Exibe as opções disponíveis no menu."""
        print("\n--- Super Calculadora - Menu Principal ---")
        for key, (descricao, _) in self.opcoes.items():
            print(f"[{key}] - {descricao}")
        print("--------------------------------------------")

    def executar(self):
        """Loop principal para executar o menu."""
        while True:
            self.exibir_menu()
            
            # Use 'strip()' para remover espaços em branco acidentais
            escolha = input("Qual a opção desejada:\n> ").strip()
            
            # Usa .get() para pegar a tupla da opção ou None se não existir
            acao = self.opcoes.get(escolha)
            
            if acao:
                # acao[1] é a função (lambda)
                resultado = acao[1]() 
                print(f"\nResultado da Ação: {resultado}")

                # Condição de saída (se a opção '0' for escolhida)
                if escolha == "0":
                    break 
            else:
                print("\n❌ Opção inválida, tente novamente.")
                
                
# Bloco de execução principal
if __name__ == "__main__":
    app = SuperCalculadora()
    app.executar()