#1. Co można wyświetlać printem?
print (5)
print ((2 + 2) * 2)

x = 34

print(x)

print('informatyka')
print (round(2.234, 2))
print(2 == 3 and 1 > 0)
print([6, 2, 8, 5, 1, 9])

#2. Formatowanie i wyświetlanie tekstu

imie = input('Podaj swoje imię: ')
nazwisko = input('Podaj swoje nazwisko: ')
wiek = int(input('Podaj swój wiek: '))

#sposob 1
"""print('Witaj ' + imie + ' ' + nazwisko + '. Masz ' + str(wiek) + ' lat. Za 5 lat będziesz mieć ' + str(wiek + 5) +' lat.')
"""

#sposob 2 (najlepszy)
'''print(f'Witaj {imie} {nazwisko}. Masz {wiek} lat. Za 5 lat będziesz miał {wiek + 5} lat.')
'''

liczba = 4.09876543
print(f'Kwota = {liczba: .2f}')

#sposob 3.1
print ('Witaj {} {}. Masz {} lat. Za 5 lat będziesz mieć {} lat.'. format(imie, nazwisko, wiek, wiek + 5))

#sposob 3.2
print ('Witaj {1} {0}. Masz {3} lat. Za 5 lat będziesz mieć {2} lat.'. format(imie, nazwisko, wiek, wiek + 5))
