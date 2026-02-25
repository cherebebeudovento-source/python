while True:
    print("calculo do 'imc' ") # asteristicos usados para fazer comentarios de linha.
    nome= input ("nome do usuario")
    altura = float (input ("digite sua altura em M:"))
    peso = float (input(" digite seu peso em kilos:"))
    idade = int(input("digite sua idade"))
    imc = peso / (altura **2)

    print("=-="*25) 
    print("valor do imc:")
    print("nome do paciente",nome,)
    print("idade do paciente", idade,"anos")
    print("altura do paciente",altura, "metros")
    print("peso do pacicente", peso, "kilos") 
    print(f"imc calculado: {imc: .2f}") # formatacao usando f stringa
    print("imc calculado: {: .2f}" .format (imc)) # formatacao usando format
    print("imc calculado:" ,round (imc,2)) #formatacao usando round
    print()
    print(" Laudo " . center (60,"="))
    print()
    print("ola,",nome, "voce tem", idade," anos de idade."
          "\nSua altura é de:",altura,"metros e o seu peso é de:",peso,"kilos"
          "\n Sua massa corporal calculada é de:",round(imc,3) )
    print()
    if imc<=18.5:
        print("Você esta abaixo do peso adequado."
              "\nProcure orientação medica.")
    elif imc >=18.5 and imc<=24.9:
        print("\"PARABENS \" \nVocê esta no peso ideal.")
    elif imc>24.9 and imc <= 29.9:
        print(" Você está acima do peso."
              "\n Procure uma orientação medica.")
    sair = input ( " Deseja realizar outra analise? (s/n)")
    if sair.lower() == "n":
        break
    else:
        print (" Vamos calcular novamente.")
print ("muito obrigado")
print (" fim programa".center(60,"="))

