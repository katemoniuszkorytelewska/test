## Przewidywanie

1. Zmieniam godzinę w kodzie z 14:32:08 na 23:59:59 w jednym miejscu.
2. Przed uruchomieniem programu przewiduję, że drugi wiersz będzie brzmiał:

Administratorze, wykryto nieudaną próbę logowania użytkownika student z adresu 192.0.2.10. Host: labhost, godzina: 23:59:59.

3. Po uruchomieniu programu sprawdzę, czy przewidywanie było zgodne z wynikiem.

## Jedno miejsce

Wartości są zdefiniowane na początku programu w zmiennych: miesiac, dzien, godzina, host, uzytkownik i adres.

Oba wiersze korzystają z tych samych zmiennych za pomocą f-stringów. Aby zmienić godzinę w obu wierszach, wystarczy zmienić wartość zmiennej godzina w jednym miejscu. Tak samo działa to dla użytkownika, hosta i adresu IP.

## Źródła i pomoc

Korzystałem z pomocy AI (ChatGPT) przy zrozumieniu wymagania i przygotowaniu rozwiązania.