bil1 = int(input('¿cuantos billetes de 100?: ')) #billestes de 100
bil2 = int(input('¿cuantos billetes de 20?: ')) #billetes de 20
bil3 = int(input('¿cuantos billetes de 5?: '))  #billetes de 5
mon = int(input('¿cuantos monedas de 1?: '))    #billetes redondos metalicos de 1

bil1 = bil1 * 100   #multiplica la cantidad de billetes por el valor del billete
bil2 = bil2 * 20    #multiplica la cantidad de billetes por el valor del billete
bil3 = bil3 * 5     #multiplica la cantidad de billetes por el valor del billete

suma = bil1 + bil2 + bil3 + mon     #suma la cantidad total de todos los billetes
print(suma)     #devulve la suma