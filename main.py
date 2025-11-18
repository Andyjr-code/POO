from personagem import Personagem

print("Alo Mundo POO!")
print("Make Pizza")
print("1. Cadastrar pizzaria")
print("2. Listar pizzaria")
print("3. Ativar pizzaria")
print("4. Sair pizzaria")
opcao = int(input("Escolha uma opcão: "))
print("Quais os dados do personagem?")
# snake_case
# VARIAVEL_PI = 3.14 UPPER_SNAKE_CASE
# PascalCase NomeDaClasse
# PEP-8 Convenção de código Python
p1 = Personagem(nome="Andy", idade=19, altura=1.75, peso=80, cor="branco")

# objeto é uma instância da classe
# p1 é um objeto da classe Personagem
print(f"o nome do personagem é {p1.nome}")
print(f"a idade do personagem é {p1.idade}")
print(f"a altura do personagem é {p1.altura}")
print(f"o peso do personagem é {p1.peso}")  
print(f"a cor do personagem é {p1.cor}")
