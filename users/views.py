import json

from django.http import JsonResponse

from .models import User


def users(request):

    # GET /users/
    if request.method == "GET":

        nome = request.GET.get("nome")
        email = request.GET.get("email")

        users = User.objects.all()

        if nome:
            users = users.filter(nome=nome)

        if email:
            users = users.filter(email=email)

        data = []

        for user in users:
            data.append({
                "id": user.id,
                "nome": user.nome,
                "email": user.email
            })

        return JsonResponse({
            "users": data
        }, status=200)

    # POST /users/
    elif request.method == "POST":

        try:
            data = json.loads(request.body)

        except json.JSONDecodeError:
            return JsonResponse({
                "error": "JSON non valido"
            }, status=400)

        nome = data.get("nome")
        email = data.get("email")

        if not nome:
            return JsonResponse({
                "error": "Nome obbligatorio"
            }, status=400)

        if not email:
            return JsonResponse({
                "error": "Email obbligatoria"
            }, status=400)

        user = User.objects.create(
            nome=nome,
            email=email
        )

        return JsonResponse({
            "status": "created",
            "id": user.id,
            "nome": user.nome,
            "email": user.email
        }, status=201)

    return JsonResponse({
        "error": "Metodo non supportato"
    }, status=405)


def user_detail(request, user_id):

    try:
        user = User.objects.get(id=user_id)

    except User.DoesNotExist:
        return JsonResponse({
            "error": "Utente non trovato"
        }, status=404)

    # GET /users/<id>/
    if request.method == "GET":

        return JsonResponse({
            "id": user.id,
            "nome": user.nome,
            "email": user.email
        }, status=200)

    # PUT /users/<id>/
    elif request.method == "PUT":

        try:
            data = json.loads(request.body)

        except json.JSONDecodeError:
            return JsonResponse({
                "error": "JSON non valido"
            }, status=400)

        nome = data.get("nome")
        email = data.get("email")

        if not nome:
            return JsonResponse({
                "error": "Nome obbligatorio"
            }, status=400)

        if not email:
            return JsonResponse({
                "error": "Email obbligatoria"
            }, status=400)

        user.nome = nome
        user.email = email

        user.save()

        return JsonResponse({
            "message": "Utente modificato",
            "id": user.id,
            "nome": user.nome,
            "email": user.email
        }, status=200)

    # DELETE /users/<id>/
    elif request.method == "DELETE":

        user.delete()

        return JsonResponse({
            "message": "Utente eliminato"
        }, status=200)

    return JsonResponse({
        "error": "Metodo non supportato"
    }, status=405)
