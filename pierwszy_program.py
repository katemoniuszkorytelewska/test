# Dane programu – każda wartość jest zdefiniowana tylko raz
miesiac = "Nov"
dzien = "21"
godzina = "14:32:08"
host = "labhost"
uzytkownik = "student"
adres = "192.0.2.10"

# Pierwszy wiersz – dziennik SSH
print(f"{miesiac} {dzien} {godzina} {host} sshd: Failed password for {uzytkownik} from {adres}")

# Drugi wiersz – informacja dla administratora
print(f"Administratorze, wykryto nieudaną próbę logowania użytkownika {uzytkownik} z adresu {adres}. Host: {host}, godzina: {godzina}.")