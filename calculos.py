# -*- coding: utf-8 -*-
"""
SUPER CALCULADORA MATEMÁTICA EM PYTHON
Este módulo implementa uma calculadora organizada por classes, cada uma 
representando um domínio matemático. A classe principal, SuperCalculadora,
gerencia o menu interativo para acesso a todas as funções.
"""
import math
import cmath # Para lidar com números complexos de forma mais robusta

# ==========================================================
# 1. CLASSES DE CÁLCULO
# ==========================================================

class Aritmetica:
    """
    Funções básicas de aritmética.
    Todos os métodos são estáticos pois não dependem do estado da classe.
    """
    
    @staticmethod
    def soma(a, b):
        """Soma dois valores."""
        return a + b

    @staticmethod
    def subtracao(a, b):
        """Subtrai b de a."""
        return a - b

    @staticmethod
    def multiplicacao(a, b):
        """Multiplica dois valores."""
        return a * b

    @staticmethod
    def divisao(a, b):
        """Divide a por b. Trata divisão por zero."""
        if b == 0:
            return "Erro: Divisão por zero não permitida."
        return a / b

    @staticmethod
    def potencia(base, expoente):
        """Calcula base^expoente."""
        return base ** expoente

    @staticmethod
    def raiz_quadrada(x):
        """Retorna a raiz quadrada de x."""
        if x < 0:
            # Retorna um número complexo para raízes negativas
            return cmath.sqrt(x)
        return math.sqrt(x)

    @staticmethod
    def porcentagem(valor, percentual):
        """Calcula percentual de um valor."""
        return valor * (percentual / 100)

class Algebra:
    """
    Funções de álgebra, incluindo Bhaskara e funções polinomiais.
    """
    
    @staticmethod
    def funcao_primeiro_grau(a, b, x):
        """Representa f(x) = a*x + b."""
        return a * x + b

    @staticmethod
    def funcao_segundo_grau(a, b, c, x):
        """Representa f(x) = a*x² + b*x + c."""
        return a * x**2 + b * x + c

    @staticmethod
    def bhaskara(a, b, c):
        """Resolve a equação do 2º grau: ax² + bx + c = 0."""
        if a == 0:
            return "Erro: 'a' não pode ser zero para uma equação do 2º grau."
        
        delta = b**2 - 4*a*c
        
        if delta < 0:
            # Usa cmath para raízes complexas
            x1 = (-b + cmath.sqrt(delta)) / (2*a)
            x2 = (-b - cmath.sqrt(delta)) / (2*a)
            return f"Raízes complexas: x1={x1}, x2={x2}"
        elif delta == 0:
            x = -b / (2*a)
            return f"Raiz real única: x={x}"
        else:
            x1 = (-b + math.sqrt(delta)) / (2*a)
            x2 = (-b - math.sqrt(delta)) / (2*a)
            return (x1, x2)

class Trigonometria:
    """
    Funções trigonométricas (usando radianos).
    """
    
    @staticmethod
    def seno(x_radianos):
        """Retorna sin(x), onde x está em radianos."""
        return math.sin(x_radianos)

    @staticmethod
    def cosseno(x_radianos):
        """Retorna cos(x), onde x está em radianos."""
        return math.cos(x_radianos)

    @staticmethod
    def tangente(x_radianos):
        """Retorna tan(x), onde x está em radianos."""
        return math.tan(x_radianos)

    @staticmethod
    def arcoseno(x):
        """Retorna arcsin(x) em radianos. x deve estar entre -1 e 1."""
        if not (-1 <= x <= 1):
             return "Erro: O valor deve estar entre -1 e 1."
        return math.asin(x)

    @staticmethod
    def lei_dos_cossenos(a, b, angulo_C_radianos):
        """Calcula o lado oposto 'c' no triângulo: c² = a² + b² - 2ab*cos(C)."""
        if angulo_C_radianos < 0 or angulo_C_radianos > math.pi:
            return "Erro: Ângulo deve ser entre 0 e pi (0 a 180°)."
        
        c_quadrado = a**2 + b**2 - 2*a*b*math.cos(angulo_C_radianos)
        if c_quadrado < 0:
            # Isso só deve acontecer por erro de precisão em ângulos próximos a 180°
            return 0.0
        return math.sqrt(c_quadrado)

class GeometriaPlana:
    """
    Funções para cálculo de área e perímetro de figuras planas.
    """
    
    @staticmethod
    def area_quadrado(lado):
        """Área de um quadrado (lado * lado)."""
        return lado * lado

    @staticmethod
    def area_retangulo(largura, altura):
        """Área de um retângulo (largura * altura)."""
        return largura * altura

    @staticmethod
    def area_triangulo(base, altura):
        """Área de um triângulo ((base * altura) / 2)."""
        return (base * altura) / 2

    @staticmethod
    def comprimento_circunferencia(raio):
        """Comprimento (perímetro) da circunferência (2 * pi * raio)."""
        return 2 * math.pi * raio

    @staticmethod
    def area_circulo(raio):
        """Área do círculo (pi * raio²)."""
        return math.pi * raio**2

class GeometriaEspacial:
    """
    Funções para cálculo de volume de sólidos geométricos.
    """
    
    @staticmethod
    def volume_cubo(lado):
        """Volume do cubo (lado³)."""
        return lado**3

    @staticmethod
    def volume_esfera(raio):
        """Volume da esfera ((4/3) * pi * raio³)."""
        return (4/3) * math.pi * raio**3

    @staticmethod
    def volume_cilindro(raio, altura):
        """Volume do cilindro (pi * raio² * altura)."""
        return math.pi * raio**2 * altura

class Estatistica:
    """
    Funções de estatística e análise de dados.
    """
    
    @staticmethod
    def media(lista):
        """Média aritmética de uma lista de números."""
        if not lista:
            return "Erro: A lista não pode estar vazia."
        return sum(lista) / len(lista)

    @staticmethod
    def variancia(lista):
        """Variância populacional de uma lista de números."""
        if len(lista) < 1:
            return "Erro: A lista deve conter pelo menos um elemento."
        
        m = Estatistica.media(lista)
        if isinstance(m, str): # Propaga erro de lista vazia
            return m
            
        # Calcula a soma dos quadrados das diferenças
        soma_quadrados = sum((x - m)**2 for x in lista)
        return soma_quadrados / len(lista)

    @staticmethod
    def desvio_padrao(lista):
        """Desvio padrão populacional (raiz quadrada da variância)."""
        v = Estatistica.variancia(lista)
        if isinstance(v, str): # Propaga erro
            return v
        return math.sqrt(v)

class AlgebraLinear:
    """
    Funções básicas de álgebra linear para vetores.
    """
    
    @staticmethod
    def produto_escalar(v1, v2):
        """Calcula o produto escalar (dot product) de dois vetores."""
        if len(v1) != len(v2):
            return "Erro: Os vetores devem ter o mesmo número de elementos."
        return sum(a*b for a, b in zip(v1, v2))

    @staticmethod
    def norma(v):
        """Calcula a norma Euclidiana (magnitude) do vetor."""
        return math.sqrt(sum(x**2 for x in v))

class Complexos:
    """
    Funções para operações com números complexos (a + bj).
    """
    
    @staticmethod
    def modulo_complexo(z):
        """Módulo (magnitude) de um número complexo."""
        # A função abs() em Python lida nativamente com números complexos
        return abs(z)

    @staticmethod
    def conjugado(z):
        """O conjugado de um número complexo."""
        # O método conjugate() em números complexos nativos do Python
        return z.conjugate()

class Sequencias:
    """
    Fórmulas para Progressões Aritméticas (PA) e Geométricas (PG).
    """
    
    @staticmethod
    def termo_pa(a1, n, r):
        """Termo geral da PA: a_n = a1 + (n - 1) * r."""
        if n < 1:
            return "Erro: 'n' (posição do termo) deve ser maior ou igual a 1."
        return a1 + (n - 1) * r

    @staticmethod
    def termo_pg(a1, n, q):
        """Termo geral da PG: a_n = a1 * q^(n - 1)."""
        if n < 1:
            return "Erro: 'n' (posição do termo) deve ser maior ou igual a 1."
        return a1 * q**(n - 1)


# ==========================================================
# 2. CLASSE CONTROLADORA E MENU INTERATIVO
# ==========================================================

class SuperCalculadora:
    """
    Classe principal que gerencia o menu e a interação com o usuário.
    """

    def __init__(self):
        """
        Inicializa o mapeamento de opções do menu principal e dos submenus.
        """
        # --- Mapeamento do Menu Principal ---
        self.opcoes = {
            "1": ("Aritmética", self._menu_aritmetica),
            "2": ("Álgebra", self._menu_algebra),
            "3": ("Trigonometria", self._menu_trigonometria),
            "4": ("Geometria Plana", self._menu_geometria_plana),
            "5": ("Geometria Espacial", self._menu_geometria_espacial),
            "6": ("Estatística", self._menu_estatistica),
            "7": ("Álgebra Linear", self._menu_algebra_linear),
            "8": ("Números Complexos", self._menu_complexos),
            "9": ("Sequências (PA/PG)", self._menu_sequencias),
            "0": ("Sair do Programa", lambda: "Programa Encerrado.")
        }
        
        # --- Mapeamento dos Submenus (Funções a serem chamadas) ---
        self.submenus = {
            "Aritmética": {
                "1": ("Soma (a, b)", lambda: self._executar_operacao(Aritmetica.soma, ["a", "b"])),
                "2": ("Subtração (a, b)", lambda: self._executar_operacao(Aritmetica.subtracao, ["a", "b"])),
                "3": ("Multiplicação (a, b)", lambda: self._executar_operacao(Aritmetica.multiplicacao, ["a", "b"])),
                "4": ("Divisão (a, b)", lambda: self._executar_operacao(Aritmetica.divisao, ["a", "b"])),
                "5": ("Potência (base, expoente)", lambda: self._executar_operacao(Aritmetica.potencia, ["base", "expoente"])),
                "6": ("Raiz Quadrada (x)", lambda: self._executar_operacao(Aritmetica.raiz_quadrada, ["x"])),
                "7": ("Porcentagem (valor, percentual)", lambda: self._executar_operacao(Aritmetica.porcentagem, ["valor", "percentual"])),
            },
            "Álgebra": {
                "1": ("Função 1º grau: a*x + b", lambda: self._executar_operacao(Algebra.funcao_primeiro_grau, ["a", "b", "x"])),
                "2": ("Função 2º grau: a*x² + b*x + c", lambda: self._executar_operacao(Algebra.funcao_segundo_grau, ["a", "b", "c", "x"])),
                "3": ("Bhaskara (raízes)", lambda: self._executar_operacao(Algebra.bhaskara, ["a", "b", "c"])),
            },
            "Trigonometria": {
                "1": ("Seno (radianos)", lambda: self._executar_operacao(Trigonometria.seno, ["ângulo em radianos"])),
                "2": ("Cosseno (radianos)", lambda: self._executar_operacao(Trigonometria.cosseno, ["ângulo em radianos"])),
                "3": ("Tangente (radianos)", lambda: self._executar_operacao(Trigonometria.tangente, ["ângulo em radianos"])),
                "4": ("Arcoseno (valor x)", lambda: self._executar_operacao(Trigonometria.arcoseno, ["x (-1 a 1)"])),
                "5": ("Lei dos Cossenos", lambda: self._executar_operacao(Trigonometria.lei_dos_cossenos, ["lado a", "lado b", "ângulo C em radianos"])),
            },
            "Geometria Plana": {
                "1": ("Área do Quadrado", lambda: self._executar_operacao(GeometriaPlana.area_quadrado, ["lado"])),
                "2": ("Área do Retângulo", lambda: self._executar_operacao(GeometriaPlana.area_retangulo, ["largura", "altura"])),
                "3": ("Área do Triângulo", lambda: self._executar_operacao(GeometriaPlana.area_triangulo, ["base", "altura"])),
                "4": ("Comprimento da Circunferência", lambda: self._executar_operacao(GeometriaPlana.comprimento_circunferencia, ["raio"])),
                "5": ("Área do Círculo", lambda: self._executar_operacao(GeometriaPlana.area_circulo, ["raio"])),
            },
            "Geometria Espacial": {
                "1": ("Volume do Cubo", lambda: self._executar_operacao(GeometriaEspacial.volume_cubo, ["lado"])),
                "2": ("Volume da Esfera", lambda: self._executar_operacao(GeometriaEspacial.volume_esfera, ["raio"])),
                "3": ("Volume do Cilindro", lambda: self._executar_operacao(GeometriaEspacial.volume_cilindro, ["raio", "altura"])),
            },
            "Estatística": {
                "1": ("Média Aritmética", lambda: self._executar_operacao_lista(Estatistica.media)),
                "2": ("Variância", lambda: self._executar_operacao_lista(Estatistica.variancia)),
                "3": ("Desvio Padrão", lambda: self._executar_operacao_lista(Estatistica.desvio_padrao)),
            },
            "Álgebra Linear": {
                "1": ("Produto Escalar (Vetores)", lambda: self._executar_operacao_vetor(AlgebraLinear.produto_escalar)),
                "2": ("Norma (Magnitude do Vetor)", lambda: self._executar_operacao_vetor(AlgebraLinear.norma, num_vetores=1)),
            },
            "Números Complexos": {
                "1": ("Módulo de um Complexo", lambda: self._executar_operacao_complexo(Complexos.modulo_complexo, "Número complexo (ex: 3+4j)")),
                "2": ("Conjugado de um Complexo", lambda: self._executar_operacao_complexo(Complexos.conjugado, "Número complexo (ex: 3+4j)")),
            },
            "Sequências (PA/PG)": {
                "1": ("Termo Geral da PA", lambda: self._executar_operacao(Sequencias.termo_pa, ["a1 (primeiro termo)", "n (posição)", "r (razão)"])),
                "2": ("Termo Geral da PG", lambda: self._executar_operacao(Sequencias.termo_pg, ["a1 (primeiro termo)", "n (posição)", "q (razão)"])),
            }
        }

    # --- Métodos de Entrada de Dados ---

    def _pegar_numero(self, nome_parametro):
        """Tenta obter um float/int do usuário, com tratamento de erro."""
        while True:
            try:
                # Use float() para permitir decimais
                valor = float(input(f"Insira o valor para '{nome_parametro}': "))
                # Converte para int se for um número inteiro exato (para melhor clareza)
                if valor == int(valor):
                    return int(valor)
                return valor
            except ValueError:
                print("❌ Entrada inválida. Por favor, insira um número.")

    def _pegar_lista_numeros(self):
        """Obtém uma lista de números separados por vírgula."""
        while True:
            entrada = input("Insira os números separados por vírgula (ex: 1, 2.5, 3):\n> ").strip()
            if not entrada:
                print("❌ Entrada vazia. Por favor, insira pelo menos um número.")
                continue
            
            try:
                # Remove espaços em branco e converte cada parte para float
                lista = [float(x.strip()) for x in entrada.split(',')]
                # Tenta converter para int se for exato
                return [int(x) if x == int(x) else x for x in lista]
            except ValueError:
                print("❌ Formato inválido. Certifique-se de usar apenas números e vírgulas.")

    def _pegar_vetor_numeros(self, num_vetor):
        """Obtém um vetor de números."""
        while True:
            entrada = input(f"Insira o vetor {num_vetor} (elementos separados por vírgula):\n> ").strip()
            if not entrada:
                print("❌ Entrada vazia. Por favor, insira pelo menos um número.")
                continue
            
            try:
                # Remove espaços em branco e converte cada parte para float
                vetor = [float(x.strip()) for x in entrada.split(',')]
                return [int(x) if x == int(x) else x for x in vetor]
            except ValueError:
                print("❌ Formato inválido. Certifique-se de usar apenas números e vírgulas.")
                
    def _pegar_numero_complexo(self, prompt):
        """Obtém um número complexo no formato a+bj ou a+bJ."""
        while True:
            try:
                entrada = input(f"Insira o {prompt}:\n> ").strip()
                # Usa a função nativa complex() do Python para parsing
                return complex(entrada)
            except ValueError:
                print("❌ Formato inválido. Use o formato 'a+bj' (ex: 3-5j) ou apenas a parte real/imaginária.")

    # --- Métodos de Execução ---

    def _executar_operacao(self, funcao, nomes_parametros):
        """
        Coleta parâmetros numéricos do usuário e executa uma função.
        """
        argumentos = []
        print("-" * 30)
        for nome in nomes_parametros:
            argumentos.append(self._pegar_numero(nome))
        
        try:
            resultado = funcao(*argumentos)
            return f"✅ Resultado: {resultado}"
        except Exception as e:
            return f"❌ Erro na execução da função: {e}"

    def _executar_operacao_lista(self, funcao):
        """
        Coleta uma lista de números do usuário e executa uma função de estatística.
        """
        print("-" * 30)
        lista = self._pegar_lista_numeros()
        
        try:
            resultado = funcao(lista)
            # Se a função retornar uma string, assume-se que é uma mensagem de erro
            if isinstance(resultado, str) and resultado.startswith("Erro:"):
                return resultado
            return f"✅ Resultado: {resultado}"
        except Exception as e:
            return f"❌ Erro na execução da função: {e}"

    def _executar_operacao_vetor(self, funcao, num_vetores=2):
        """
        Coleta um ou dois vetores de números do usuário.
        """
        print("-" * 30)
        v1 = self._pegar_vetor_numeros(1)
        
        if num_vetores == 2:
            v2 = self._pegar_vetor_numeros(2)
            argumentos = [v1, v2]
        else:
            argumentos = [v1]
            
        try:
            resultado = funcao(*argumentos)
            # Se a função retornar uma string, assume-se que é uma mensagem de erro
            if isinstance(resultado, str) and resultado.startswith("Erro:"):
                return resultado
            return f"✅ Resultado: {resultado}"
        except Exception as e:
            return f"❌ Erro na execução da função: {e}"
            
    def _executar_operacao_complexo(self, funcao, prompt):
        """
        Coleta um número complexo do usuário e executa uma função.
        """
        print("-" * 30)
        z = self._pegar_numero_complexo(prompt)
        
        try:
            resultado = funcao(z)
            return f"✅ Resultado: {resultado}"
        except Exception as e:
            return f"❌ Erro na execução da função: {e}"

    # --- Métodos de Menu ---
    
    def _exibir_submenu(self, titulo_menu, menu_map):
        """Exibe e gerencia um submenu específico."""
        while True:
            print(f"\n--- Super Calculadora - {titulo_menu} ---")
            
            # Exibe as opções específicas do submenu
            for key, (descricao, _) in menu_map.items():
                print(f"[{key}] - {descricao}")
            
            print("[9] - Voltar ao Menu Principal")
            print("--------------------------------------------")
            
            escolha = input("Qual a opção desejada:\n> ").strip()
            
            if escolha == "9":
                # Opção para voltar
                print(f"Voltando para o Menu Principal...")
                break
                
            acao = menu_map.get(escolha)
            
            if acao:
                # acao[1] é a função (lambda) que executa a operação
                resultado = acao[1]() 
                print(f"\n{resultado}\n") # Exibe o resultado da operação
            else:
                print("\n❌ Opção inválida, tente novamente.")
                
    # --- Funções para Mapeamento do Menu Principal ---
    # Cada uma delas simplesmente chama o método _exibir_submenu com o mapa correto.
    
    def _menu_aritmetica(self):
        self._exibir_submenu("Aritmética", self.submenus["Aritmética"])
        return ""
        
    def _menu_algebra(self):
        self._exibir_submenu("Álgebra", self.submenus["Álgebra"])
        return ""
        
    def _menu_trigonometria(self):
        self._exibir_submenu("Trigonometria", self.submenus["Trigonometria"])
        return ""

    def _menu_geometria_plana(self):
        self._exibir_submenu("Geometria Plana", self.submenus["Geometria Plana"])
        return ""

    def _menu_geometria_espacial(self):
        self._exibir_submenu("Geometria Espacial", self.submenus["Geometria Espacial"])
        return ""

    def _menu_estatistica(self):
        self._exibir_submenu("Estatística", self.submenus["Estatística"])
        return ""

    def _menu_algebra_linear(self):
        self._exibir_submenu("Álgebra Linear", self.submenus["Álgebra Linear"])
        return ""

    def _menu_complexos(self):
        self._exibir_submenu("Números Complexos", self.submenus["Números Complexos"])
        return ""

    def _menu_sequencias(self):
        self._exibir_submenu("Sequências (PA/PG)", self.submenus["Sequências (PA/PG)"])
        return ""

    # --- Loop Principal ---

    def exibir_menu_principal(self):
        """Exibe as opções disponíveis no menu principal."""
        print("\n--- Super Calculadora - Menu Principal ---")
        for key, (descricao, _) in self.opcoes.items():
            print(f"[{key}] - {descricao}")
        print("--------------------------------------------")

    def executar(self):
        """Loop principal para executar o menu."""
        while True:
            self.exibir_menu_principal()
            
            # Use 'strip()' para remover espaços em branco acidentais
            escolha = input("Qual a opção desejada:\n> ").strip()
            
            # Usa .get() para pegar a tupla da opção ou None se não existir
            acao = self.opcoes.get(escolha)
            
            if acao:
                # acao[1] é a função ou método (lambda ou self._menu_...)
                resultado = acao[1]() 
                
                # Só imprime o resultado se for uma string (normalmente a mensagem de saída)
                if isinstance(resultado, str) and resultado: 
                    print(f"\n{resultado}")

                # Condição de saída (se a opção '0' for escolhida)
                if escolha == "0":
                    break 
            else:
                print("\n❌ Opção inválida, tente novamente.")

# Execução do Programa
if __name__ == "__main__":
    calc = SuperCalculadora()
    calc.executar()