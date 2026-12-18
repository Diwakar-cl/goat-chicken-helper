from fastapi import FastAPI

app = FastAPI(title="Goat & Chicken Helper")

animals = [
    {"id":1, "name":"Ruby", "species":"goat", "age_years": 2, "age_months": 6},
    {"id":2, "name":"Roger", "species":"goat", "age_years": 5, "age_months": 2},
    {"id":3, "name":"Lukas", "species":"chicken", "age_years": 0, "age_months": 3}
]

@app.get("/")
def  home():
    return {"message": "Welcome to the Goat & Chicken Helper APP!"}

@app.get("/animals")
def get_animals():
    return {"animals": animals}

@app.get("/animals/goats")
def get_goats():
    goats = [animal for animal in animals if animal["species"] == "goat"]
    return {"goats": goats}

@app.get("/animals/chickens")
def get_chickens():
    chickens = [animal for animal in animals if animal["species"] == "chicken"]
    return {"chickens": chickens}
