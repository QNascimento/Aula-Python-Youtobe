faturamento = 1000
custo = 600

lucro = faturamento - custo
margem = lucro /faturamento

#print("O lucro foi de" + str(lucro)lucro + "e o faturamento foi de" + str(faturamento))
texto = f"O lucro foi de R${lucro:,.2f} e o faturamento foi de R${faturamento:,.2f} e a margem de {margem:,.0%}" # o "," coloca o separador de milhar ".2f" diz que tem duas casas decimais
print(texto)

email = " EMAIL_FALSO@gmail.com "

print(email.lower()) # rescreve em letra minusculas
print(email.strip()) #faz correçao da formataçao, tipo espaços duplos
print(email)

# tamanho
print(len(email))

# posiçao
posiçao = email.find("@") #quando coloca o find ele retorna a posiçao do carater, se houver mais de um ele retorna o primeiro carater encontrado
print(posiçao)
print(email[11:13]) #vai incluir o carater da posiçao 11 e nao vai incuir a posiçao 13
print(email[11:])  # da posiçao 11 ate o final

#pedaços de texto
servidor = email[posiçao+1:]
print(servidor)

# trocar um pedaço do texto
novo_email = email.replace("gmail.com", "yahoo.com") #substitui texto por outro
print(novo_email)

nome ="joao lira"
nome = nome.capitalize() # coloca so a primeira letra em maiuscula
print(nome)
nome = nome.title() #coloca todos a primeira letra maiuscula em todas as palavras
print(nome)
nome = nome.upper() #todas as letras maiuscula
print(nome)

# exercicio
nome = "joao paulo lira"
email = "emailfalsodolira@gmail.com"

# descubra o servidor

posiçao = email.find("@")
print("o servidor é " + email[posiçao+1:])

#descubra o primeiro nome do usuario
print("O 1º nome é " + nome[0: nome.find(" ")])

#criar uma msg personalizada "Usuario "primeiro nome" foi cadastrado com sucesso no email tal"
print( f"Usuario {nome[0:nome.find(" ")]} foi cadastrado com sucesso no email {email}")
#
