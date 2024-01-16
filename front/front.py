from flask import Flask, render_template, redirect, url_for, request, g, Blueprint, session
#ajouter le chemin du dossier parent au chemin de recherche Python
import sys
sys.path.append('.')
#importer le module depuis le dossier
from utils.db_utils import *
from utils.messages import * 

front = Blueprint("front", __name__, template_folder='templates', static_folder='static', static_url_path='/front/static/')

def create_reverse_lookup_id(data):
    reverse_lookup_id = {}
    for id_plant, plant in data.items():
        reverse_lookup_id[plant['login']] = id_plant
    return reverse_lookup_id

# reverse_data = create_reverse_lookup_id(data)

@front.route('/')
def index():
    if 'login' in session:
        [user_id] = get_id_from_login(session['login'])
        if 'user_favorites_plants_dictionary' in session:
            return render_template('index.html', data=data, user_favorites_plants=get_user_favorites_plants(user_id), is_heart_button_activate = True)
        return render_template('index.html', data=data, user_favorites_plants=get_user_favorites_plants(user_id))
    return render_template('index.html', data=data)

@front.route('/detail/<id_plant>')
def detail(id_plant):
    f = get_plant(id_plant)
    # Get the only key of the dict
    f = tuple_to_dic(list(f.keys())[0])
    plant_id = list(f.keys())[0]
    f = f[plant_id]
    print(f)
    return render_template('detail.html', plant_id=plant_id, p=f, data=data)

@front.route('/select/<id_plant>')
def select(id_plant):
    if 'selected' in session :
        if not int(id_plant) in session['selected']:
            session['selected']+= [int(id_plant)]
    else : 
        session['selected'] = [int(id_plant)]
    print(session['selected'])
    return redirect('/')

@front.route('/unselect/<id_plant>')
def unselect(id_plant):
    session['selected'] = [p for p in session['selected'] if p != int(id_plant)]
    print(session['selected'])
    return redirect('/')

@front.route('/add', methods = ['POST'])
def add():
    data = request.form
    id_plant = data.get('id_plant')
    name_plant = data.get('name_plant')
    image = data.get('image')
    likes = data.get('likes')
    dislikes = data.get('dislikes')
    influence = data.get('influence')
    private = data.get('private')
    add_plant(id_plant, name_plant, image, likes, dislikes, influence, private)

@front.route('/get_polygon', methods=['GET', 'POST'])
def get_polygon():
    data = request.get_json()
    points = data['points']
    points = [x for x in points if x is not None] # dirty fix

    # Transforme les cordoonnées 2 par 2 [x1, y1, x2, y2] en points dans un tuple [(x1, y1), (x2, y2)]. 
    # On divise par la taille de la grille pour avoir des coordoonées simples.
    # gridSize = 20 donc [0, 20] devient [0, 1]
    polygon_points = [[points[i] // 3, points[i + 1] // 3] for i in range(0, len(points)-1, 2)]
    print(polygon_points)
    return polygon_points

@front.route('/register', methods=['GET', 'POST'])
def register():
    data = request.form.to_dict()
    is_form_completed = data != {} and all(d for d in data.values())
    message_visibility = False
    message = None
    url_rule = str(request.url_rule)[1:]

    if is_form_completed:
        if get_email(data['email']):
            message_visibility, message = True, Errors.EMAIL_ALREADY_LINKED.value
        elif get_login(data['login']):
            message_visibility, message = True, Errors.LOGIN_ALREADY_LINKED.value
        else: 
            insert_user(tuple(data.values()))
            return redirect('login')
    elif data:
        message_visibility, message = True, Errors.ALL_INPUTS_MUST_BE_FILLED.value

    return render_template('register.html', message_visibility=message_visibility, message=message, url_rule=url_rule)


@front.route('/login', methods=['GET', 'POST'])
def login():
    data = request.form.to_dict()
    is_form_completed = data != {} and all(d for d in data.values())
    message_visibility = False
    message = None
    url_rule = str(request.url_rule)[1:]

    if is_form_completed:
        form_login, form_password = data.get('login'), data.get('password')

        if get_login(form_login):
            [db_login] = get_login(form_login)
            [db_password] = get_password_from_login(form_login)

            if db_login and form_password == db_password:
                session['login'] = form_login
                return redirect('/')
            else:
                message_visibility = True
        else:
            message_visibility = True
    elif data:
        message_visibility = True

    if message_visibility:
        message = Errors.LOGIN_OR_PASSWORD_INCORRECT.value
                
    return render_template('login.html', message_visibility = message_visibility, message = message, url_rule = url_rule)

@front.route('/logout')
def logout():
    del session['login']
    return redirect('/')

@front.route('/favorites', methods=['POST'])
def favorites():
    [user_id] = get_id_from_login(session['login'])
    request_data = request.get_json()

    if type(request_data) == bool:
        if request_data:
            def get_user_favorites_plants_dictionary():
                return {plant_id: plant for plant_id, plant in data.items() if plant_id in get_user_favorites_plants(user_id)}
            session['user_favorites_plants_dictionary'] = get_user_favorites_plants_dictionary()
        else:
            del session['user_favorites_plants_dictionary']
    else:
        plant_id = int(request_data)

        if plant_id not in get_user_favorites_plants(user_id):
            insert_favorite_plant(user_id, plant_id)
        else:
            delete_favorite_plant(user_id, plant_id)

    return redirect('/')
    
@front.route('/profile', methods=['GET', 'POST'])
def profile():
    [user_information] = get_user_information(session['login'])
    last_name = user_information[0]
    first_name = user_information[1]
    email = user_information[2]
    password = user_information[3]
    message_visibility = False
    message = None

    if request.method == 'POST': 
        data = request.form.to_dict()
        is_form_completed = data != {} and all(d for d in data.values())

        if is_form_completed:
            form_email = data.get('email')
            [user_email] = get_email_from_login(session['login'])

            print(form_email, user_email, get_email(form_email))

            if not get_email(form_email) or form_email == user_email:
                update_user_information(data.get('last_name'), data.get('first_name'), data.get('email'), data.get('password'), session['login'])
                return redirect('/')
            else:
                message_visibility = True
                message = Errors.EMAIL_ALREADY_LINKED.value
        else:
            message_visibility = True
            message = Errors.ALL_INPUTS_MUST_BE_FILLED.value

    return render_template('profile.html', last_name = last_name, first_name = first_name, email = email, login = session['login'], password = password, message_visibility = message_visibility, message = message)

@front.route('/delete_account')
def delete_account():
    delete_user(session['login'])
    return redirect('logout')