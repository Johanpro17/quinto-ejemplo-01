print("""
    Bienvenido al sistema de circunferencia
    /*BIENVENIDO AL SISTEMA DE CIRCUNFERENCIA*/
        ██████████   ❤️❤️❤️❤️❤️❤️❤️❤️
            ██║            ♥♥♥ ♥♥♥
            ██║           ♥   ♥   ♥
            ██║            ♥     ♥
     ╚████████║              ♥♥♥
                     ❤️❤️❤️❤️❤️❤️❤️❤️
         
   
"""
)
      
area=0
peri=0
print("Area y perímetro de la circunferencia")
print("=====================================")
print()
radio = float(input("Igrse radio: "))
area = 3.14*radio*radio
peri = 2*3.14*radio
print("Mostrando Resultados")
print("Area       : ",area.__round__(2))
print("Perimetro  : ",peri.__round__(2))
while(True):
        try:
            op = int(input("Desea continuar : Si=1/NO=0 "))
            if (op==0 or op==1):
               break
            else:
                print("Animal, solo ingrese 1 o 0")
        except:
            print("Makanaki, no letras")
    if(op==0):
        break
print()
print("Ud a terminado el sistema de circunferencia")
print("Gracias por usar el sistema de circunferencia")
    
