def menu ():
    print('1. Guardar notas')
    print('2. Ver notas')
    print('3. Salir')

def guardar_notas():
    nota = input('Ingrese la nota: ')
    file = open('notas.txt', 'a')
    file.write(nota + '\n')
    print('La nota se guardo correctamente.')
    file.close()


    

def ver_notas():
    file = open('notas.txt', 'r')
    nota = file.read()
    print('Las notas guardadas son: ')
    for i in nota.splitlines():
        print(f'{i}')
        
    file.close()
 


while True:
    menu()
    try:
        opcion = int(input('Seleccione una opción:'))
    except:
        print('Opcion invalida.')
        continue
            
    if opcion == 1:
        guardar_notas()
    
    elif opcion == 2:
        ver_notas()

    elif opcion == 3:
        break
    
    else :
        print('Ingrese una opción valida.')
              