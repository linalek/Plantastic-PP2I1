from flask import g
import sqlite3

data = {
  1: {
    "name": "Tomate",
    "image": "/static/img/tomate.jpg",
    "likes": [2, 6, 8, 18, 14, 11],
    "dislikes": [13, 12, 15, 16, 17, 20],
    "influence": 90,
    "private": 45,
    "water_quantity": 3,
    "planting_period": "Printemps"
  },
  2: {
    "name": "Basilic",
    "image": "/static/img/basilic.jpg",
    "likes": [1, 3, 8, 18, 14, 9],
    "dislikes": [14, 18, 12, 13, 15, 16, 17, 20],
    "influence": 30,
    "private": 15,
    "water_quantity": 2,
    "planting_period": "Printemps"
  },
  3: {
    "name": "Ail",
    "image": "/static/img/ail.jpg",
    "likes": [2, 4, 5, 8, 11, 9],
    "dislikes": [11, 10, 12, 13, 15, 16, 17, 20],
    "influence": 20,
    "private": 5,
    "water_quantity": 1,
    "planting_period": "Automne"
  },
  4: {
    "name": "Oignon",
    "image": "/static/img/oignon.jpg",
    "likes": [3, 5, 18, 11, 19, 9],
    "dislikes": [11, 10, 12, 13, 15, 16, 17, 20],
    "influence": 20,
    "private": 5,
    "water_quantity": 2,
    "planting_period": "Automne"
  },
  5: {
    "name": "Échalote",
    "image": "/static/img/echalote.jpg",
    "likes": [3, 4, 18, 11, 19, 9],
    "dislikes": [12, 13, 15, 16, 17, 20],
    "influence": 20,
    "private": 5,
    "water_quantity": 2,
    "planting_period": "Automne"
  },
  6: {
    "name": "Ciboulette",
    "image": "/static/img/ciboulette.jpg",
    "likes": [1, 8, 18, 14, 11, 9],
    "dislikes": [12, 13, 15, 16, 17, 20],
    "influence": 30,
    "private": 15,
    "water_quantity": 2,
    "planting_period": "Printemps"
  },
  7: {
    "name": "Carotte",
    "image": "/static/img/carotte.jpg",
    "likes": [8, 11, 21],
    "dislikes": [ 12, 13, 15, 16, 17, 20],
    "influence": 10,
    "private": 2.5,
    "water_quantity": 2,
    "planting_period": "Printemps"
  },
  8: {
    "name": "Salade",
    "image": "/static/img/salade.jpg",
    "likes": [1, 2, 3, 6, 7, 18],
    "dislikes": [12, 13, 15, 16, 17, 20],
    "influence": 30,
    "private": 15,
    "water_quantity": 3,
    "planting_period": "Printemps"
  },
  9: {
    "name": "Courgette",
    "image": "/static/img/courgette.jpg",
    "likes": [6, 5, 3, 4, 10, 11, 2],
    "dislikes": [12, 13, 15, 16, 17, 20],
    "influence": 150,
    "private": 60,
    "water_quantity": 3,
    "planting_period": "Printemps"
  },
  10: {
    "name": "Petit pois",
    "image": "/static/img/pois.jpg",
    "likes": [9, 11],
    "dislikes": [3, 4, 19, 12, 13, 15, 16, 17, 20],
    "influence": 20,
    "private": 5,
    "water_quantity": 2,
    "planting_period": "Hiver"
  },
  11: {
    "name": "Haricots",
    "image": "/static/img/haricot.jpg",
    "likes": [9, 1, 2, 3, 4, 5, 6, 7, 8, 10, 18],
    "dislikes": [3, 4, 19, 12, 13, 15, 16, 17, 20],
    "influence": 20,
    "private": 5,
    "water_quantity": 2,
    "planting_period": "Printemps"
  },
  12: {
    "name": "Menthe",
    "image": "/static/img/menthe.jpg",
    "likes": [],
    "dislikes": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20],
    "influence": 30,
    "private": 15,
    "water_quantity": 3,
    "planting_period": "Printemps"
  },
  13: {
    "name": "Pomme de terre",
    "image": "/static/img/patate.jpg",
    "likes": [],
    "dislikes": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20],
    "influence": 90,
    "private": 30,
    "water_quantity": 3,
    "planting_period": "Printemps"
  },
  14: {
    "name": "Fraise",
    "image": "/static/img/fraise.jpeg",
    "likes": [1, 2, 6, 8],
    "dislikes": [3, 4, 16, 15, 10, 11, 12, 13, 17, 20],
    "influence": 30,
    "private": 15,
    "water_quantity": 3,
    "planting_period": "Automne"
  },
  15: {
    "name": "Chou",
    "image": "/static/img/chou.jpg",
    "likes": [],
    "dislikes": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20],
    "influence": 45,
    "private": 15,
    "water_quantity": 3,
    "planting_period": "Automne"
  },
  16: {
    "name": "Concombre",
    "image": "/static/img/concombre.jpg",
    "likes": [],
    "dislikes": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20],
    "influence": 90,
    "private": 30,
    "water_quantity": 3,
    "planting_period": "Printemps"
  },
  17: {
    "name": "Citrouille",
    "image": "/static/img/citrouille.jpg",
    "likes": [],
    "dislikes": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20],
    "influence": 150,
    "private": 60,
    "water_quantity": 3,
    "planting_period": "Printemps"
  },
  18: {
    "name": "Persil",
    "image": "/static/img/persil.jpg",
    "likes": [1, 2, 3, 4, 5, 6, 7, 8, 11],
    "dislikes": [2, 12, 13, 15, 16, 17, 20],
    "influence": 30,
    "private": 15,
    "water_quantity": 2,
    "planting_period": "Printemps"
  },
  19: {
    "name": "Poireaux",
    "image": "/static/img/poireau.jpeg",
    "likes": [3, 4, 5, 11],
    "dislikes": [10, 11, 12, 13, 15, 16, 17, 20],
    "influence": 30,
    "private": 15,
    "water_quantity": 2,
    "planting_period": "Automne"
  },
  20: {
    "name": "Asperges",
    "image": "/static/img/asperges.jpg",
    "likes": [],
    "dislikes": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20],
    "influence": 90,
    "private": 30,
    "water_quantity": 3,
    "planting_period": "Printemps"
  },
  21: {
    "name": "Radis",
    "image": "/static/img/radis.jpg",
    "likes": [8, 7, 2],
    "dislikes": [11, 10, 15, 16, 9, 12, 13, 17, 20],
    "influence": 10,
    "private": 2.5,
    "water_quantity": 1,
    "planting_period": "Automne"
  }
}

DATABASE = "plants.db"

# [(x,), (y,)] to [x, y]
def extract_data(data):
    return [d for (d,) in data]

def tuple_to_dic(plant): #conversion d'un tuple vers le type utilisé : dictionnaire (cf exemple ci-dessus)
    if plant == []:
        return {}
    d={}
    print(f"{plant=}")
    properties = ["name", "image", "likes", "dislikes", "influence", "private", "water_quantity", "planting_period"]
    for i in range(1,len(plant)):
            if i==3 or i==4:
                if plant[i] == '':
                    d[properties[i-1]] = []
                    continue
                print(f"{plant[i]=}")
                l=list(map(int, str(plant[i]).split(',')))
                d[properties[i-1]] = l
            else:
                d[properties[i-1]] = plant[i]   
    return {plant[0]:d}

def table_to_dic(t): #conversion d'un tableau de tuple en dictionnaire de dictionnaires
    data={}
    for elt in t:
        dic1 = tuple_to_dic(elt)
        data = {**data, **dic1}
    return data

def creation_db_plants():
    manage_db('DROP TABLE IF EXISTS plants;')
    manage_db('CREATE TABLE plants (id int PRIMARY KEY, name_plant text, image text, likes text, dislikes text, influence int, private int, water_quantity int, planting_period text);')
    for key in data.keys():
        add_plant(key, data[key]["name"], data[key]["image"], data[key]["likes"], data[key]["dislikes"], data[key]["influence"], data[key]["private"], data[key]["water_quantity"], data[key]["planting_period"])

def creation_db_users():
    manage_db('DROP TABLE IF EXISTS users;')
    manage_db('CREATE TABLE users (id integer PRIMARY KEY autoincrement, last_name text, first_name text, email text, login text, password text);')

def creation_db_favorites():
    manage_db('DROP TABLE IF EXISTS favorites;')
    manage_db('CREATE TABLE favorites (user_id int, plant_id int);')

def get_data(): #récupération des éléments de la table et conversion dans le type utilisé : dictionnaire
    return table_to_dic(query_db("SELECT * FROM plants;")) #en supposant que f est un tableau de tuple

def get_plant(id_plant): #récupération d'une seule plante et conversion dans le type utilisé : dictionnaire
    return tuple_to_dic(query_db("SELECT * FROM plants WHERE id = ?;", (id_plant,))) 

def add_plant(id_plant, name_plant, image, likes, dislikes, influence, private, water_quantity, planting_period): #ajout d'une plante a la bd
    likes_str = ','.join(map(str, likes))
    dislikes_str = ','.join(map(str, dislikes))
    manage_db("INSERT INTO plants VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?);", (id_plant, name_plant, image, likes_str, dislikes_str, influence, private, water_quantity, planting_period))

def get_db(): #création de la base de données
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
    return db

def query_db(query, args=(), one=False):
    cur = get_db().execute(query, args)
    rv = cur.fetchall()
    cur.close()
    return (rv[0] if rv else None) if one else rv

def manage_db(query, args=()):
    cur = get_db().execute(query, args)
    get_db().commit()
    cur.close()

def insert_user(user_data):
    manage_db('insert into users (last_name, first_name, email, login, password) values (?, ?, ?, ?, ?)', user_data)

def get_email(email):
    return extract_data(query_db('select email from users where email = ?', (email,)))

def get_login(login):
    return extract_data(query_db('select login from users where login = ?', (login,)))

def get_password_from_login(login):
    return extract_data(query_db('select password from users where login = ?', (login,)))

def get_id_from_login(login):
    return extract_data(query_db('select id from users where login = ?', (login,)))

def get_email_from_login(login):
    return extract_data(query_db('select email from users where login = ?', (login,)))

def get_all_users():
    return query_db('select * from users')

def insert_favorite_plant(user_id, plant_id):
    manage_db('insert into favorites values (?, ?)', (user_id, plant_id))

def delete_favorite_plant(user_id, plant_id):
    manage_db('delete from favorites where user_id = ? and plant_id = ?', (user_id, plant_id))
    
def get_user_favorites_plants(user_id): 
    return extract_data(query_db('select plant_id from favorites where user_id = ?', (user_id,)))

def get_user_information(login):
    return query_db('select last_name, first_name, email, password from users where login = ?', (login,))

def update_user_information(last_name, first_name, email, password, login):
    manage_db('update users set last_name = ?, first_name = ?, email = ?, password = ? where login = ?', (last_name, first_name, email, password, login))

def delete_user(login):
    manage_db('delete from users where login = ?', (login,))

if __name__ == "__main__":
    pass