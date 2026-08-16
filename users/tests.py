import json

from django.test import TestCase

from .models import User


class UserTests(TestCase):

    # --------------------------------------------------
    # GET /users/
    # --------------------------------------------------

    def test_get_users(self):
        User.objects.create(
            nome="Fabio",
            email="fabio@email.it"
        )

        User.objects.create(
            nome="Mario",
            email="mario@email.it"
        )

        response = self.client.get("/users/")

        self.assertEqual(response.status_code, 200)

        data = response.json()

        self.assertEqual(len(data["users"]), 2)


    # --------------------------------------------------
    # GET /users/<id>/
    # --------------------------------------------------

    def test_get_single_user(self):
        user = User.objects.create(
            nome="Fabio",
            email="fabio@email.it"
        )

        response = self.client.get(
            f"/users/{user.id}/"
        )

        self.assertEqual(response.status_code, 200)

        data = response.json()

        self.assertEqual(data["id"], user.id)
        self.assertEqual(data["nome"], "Fabio")
        self.assertEqual(data["email"], "fabio@email.it")


    # --------------------------------------------------
    # GET utente inesistente
    # --------------------------------------------------

    def test_user_not_found(self):
        response = self.client.get(
            "/users/99999/"
        )

        self.assertEqual(response.status_code, 404)

        data = response.json()

        self.assertEqual(
            data["error"],
            "Utente non trovato"
        )


    # --------------------------------------------------
    # GET con filtro nome
    # --------------------------------------------------

    def test_filter_users_by_name(self):
        User.objects.create(
            nome="Fabio",
            email="fabio@email.it"
        )

        User.objects.create(
            nome="Mario",
            email="mario@email.it"
        )

        response = self.client.get(
            "/users/?nome=Fabio"
        )

        self.assertEqual(response.status_code, 200)

        data = response.json()

        self.assertEqual(len(data["users"]), 1)
        self.assertEqual(
            data["users"][0]["nome"],
            "Fabio"
        )


    # --------------------------------------------------
    # GET con filtro email
    # --------------------------------------------------

    def test_filter_users_by_email(self):
        User.objects.create(
            nome="Fabio",
            email="fabio@email.it"
        )

        User.objects.create(
            nome="Mario",
            email="mario@email.it"
        )

        response = self.client.get(
            "/users/?email=mario@email.it"
        )

        self.assertEqual(response.status_code, 200)

        data = response.json()

        self.assertEqual(len(data["users"]), 1)
        self.assertEqual(
            data["users"][0]["email"],
            "mario@email.it"
        )


    # --------------------------------------------------
    # POST /users/
    # --------------------------------------------------

    def test_create_user(self):
        data = {
            "nome": "Anna",
            "email": "anna@email.it"
        }

        response = self.client.post(
            "/users/",
            data=json.dumps(data),
            content_type="application/json"
        )

        self.assertEqual(response.status_code, 201)

        self.assertEqual(
            User.objects.count(),
            1
        )

        user = User.objects.first()

        self.assertEqual(user.nome, "Anna")
        self.assertEqual(
            user.email,
            "anna@email.it"
        )


    # --------------------------------------------------
    # POST senza nome
    # --------------------------------------------------

    def test_create_user_without_name(self):
        data = {
            "email": "anna@email.it"
        }

        response = self.client.post(
            "/users/",
            data=json.dumps(data),
            content_type="application/json"
        )

        self.assertEqual(response.status_code, 400)

        self.assertEqual(
            User.objects.count(),
            0
        )

        response_data = response.json()

        self.assertEqual(
            response_data["error"],
            "Nome obbligatorio"
        )


    # --------------------------------------------------
    # POST senza email
    # --------------------------------------------------

    def test_create_user_without_email(self):
        data = {
            "nome": "Anna"
        }

        response = self.client.post(
            "/users/",
            data=json.dumps(data),
            content_type="application/json"
        )

        self.assertEqual(response.status_code, 400)

        self.assertEqual(
            User.objects.count(),
            0
        )

        response_data = response.json()

        self.assertEqual(
            response_data["error"],
            "Email obbligatoria"
        )


    # --------------------------------------------------
    # POST con JSON non valido
    # --------------------------------------------------

    def test_create_user_invalid_json(self):
        response = self.client.post(
            "/users/",
            data="questo non è json",
            content_type="application/json"
        )

        self.assertEqual(response.status_code, 400)

        data = response.json()

        self.assertEqual(
            data["error"],
            "JSON non valido"
        )


    # --------------------------------------------------
    # PUT /users/<id>/
    # --------------------------------------------------

    def test_update_user(self):
        user = User.objects.create(
            nome="Fabio",
            email="fabio@email.it"
        )

        data = {
            "nome": "Fabio Modificato",
            "email": "nuova@email.it"
        }

        response = self.client.put(
            f"/users/{user.id}/",
            data=json.dumps(data),
            content_type="application/json"
        )

        self.assertEqual(response.status_code, 200)

        user.refresh_from_db()

        self.assertEqual(
            user.nome,
            "Fabio Modificato"
        )

        self.assertEqual(
            user.email,
            "nuova@email.it"
        )


    # --------------------------------------------------
    # DELETE /users/<id>/
    # --------------------------------------------------

    def test_delete_user(self):
        user = User.objects.create(
            nome="Fabio",
            email="fabio@email.it"
        )

        response = self.client.delete(
            f"/users/{user.id}/"
        )

        self.assertEqual(response.status_code, 200)

        self.assertEqual(
            User.objects.count(),
            0
        )
