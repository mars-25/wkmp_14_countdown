"""Odliczanie
Amimacja odliczania do zera za pomocą cyfr w stylu wyświetlacza siedmmiosegmentowego.
"""

import sys, time
import savseg # Zaimportuj nasz program sevseg.py

# (!) Zmień wartość na dowolną liczbę sekund:

secondLeft = input('Ile sekund chcesz aby zegar odliczał: ')
secondLeft = int(float(secondLeft))
message = input('Wypisz jaka wiadomość ma być wyświetlona po odliczeniu: ')

try:
    while True: # Główna pętla programu.
        # Wyczyść ekran przez wyświetlenie wilu znaków nowej linii:
        print('\n' * 60)

        # Oblicz godziny/minuty/sekundy na podstawie zmienionej secondsLeft:
        # Na przykład: 7265 to 2 godziny, 1 minuta, 5 sekund.
        # Zatem 7265 // 3600 to 2 godziny:
        hours = str(secondLeft // 3600)
        # A 7265 % 3600 to 65, natomiast 65 // 60 to 1 minuta:
        minutes = str((secondLeft % 3600) // 60)
        # I 7265 % 60 to 5 sekund:
        seconds = str(secondLeft % 60)

        # Pobierz łańcuchy znaków będące graficzną reprezentacją cyfr z modułu sevseg:
        hDigits = savseg.getSevSegStr(hours, 2)
        hTopRow, hMiddleRow, hBottomRow = hDigits.splitlines()

        mDigits = savseg.getSevSegStr(minutes, 2)
        mTopRow, mMiddleRow, mBottomRow = mDigits.splitlines()

        sDigits = savseg.getSevSegStr(seconds, 2)
        sTopRow, sMiddleRow, sBottomRow = sDigits.splitlines()

        # Wyświetl cyfry:
        print(hTopRow    + '     ' + mTopRow    + '     ' + sTopRow)
        print(hMiddleRow + '  *  ' + mMiddleRow + '  *  ' + sMiddleRow)
        print(hBottomRow + '  *  ' + mBottomRow + '  *  ' + sBottomRow)

        if secondLeft == 0:
            print()
            print(message)
            break

        print()
        print('Naciśnij Ctrl + C, by zatrzymać program.')
        time.sleep(1)   # Zrób jednosekundową pauzę.
        secondLeft -= 1
except KeyboardInterrupt:
    print('Odliczanie')
    sys.exit()  # Po naciśnięciu Ctr + C zatrzymaj program. 