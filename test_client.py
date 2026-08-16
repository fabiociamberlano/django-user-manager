import requests


BASE_URL = "http://127.0.0.1:8000/users/"


def get_users():
    response = requests.get(BASE_URL)

    print("Status:", response.status_code)
    print(response.text)


def get_user():
    user_id = input("ID utente: ")

    response = requests.get(
        f"{BASE_URL}{user_id}/"
    )

    print("Status:", response.status_code)
    print(response.text)


def create_user():
    nome = input("Nome: ")
    email = input("Email: ")

    data = {
        "nome": nome,
        "email": email
    }

    response = requests.post(
        BASE_URL,
        json=data
    )

    print("Status:", response.status_code)
    print(response.text)


def update_user():
    user_id = input("ID utente da modificare: ")

    nome = input("Nuovo nome: ")
    email = input("Nuova email: ")

    data = {
        "nome": nome,
        "email": email
    }

    response = requests.put(
        f"{BASE_URL}{user_id}/",
        json=data
    )

    print("Status:", response.status_code)
    print(response.text)


def delete_user():
    user_id = input("ID utente da eliminare: ")

    response = requests.delete(
        f"{BASE_URL}{user_id}/"
    )

    print("Status:", response.status_code)
    print(response.text)


def menu():

    while True:

        print("\n--- DJANGO USER MANAGER ---")
        print("1 - Lista utenti")
        print("2 - Cerca utente per ID")
        print("3 - Crea utente")
        print("4 - Modifica utente")
        print("5 - Elimina utente")
        print("0 - Esci")

        scelta = input("\nScelta: ")

        if scelta == "1":
            get_users()

        elif scelta == "2":
            get_user()

        elif scelta == "3":
            create_user()

        elif scelta == "4":
            update_user()

        elif scelta == "5":
            delete_user()

        elif scelta == "0":
            print("Chiusura client.")
            break

        else:
            print("Scelta non valida.")


if __name__ == "__main__":
    menu()
