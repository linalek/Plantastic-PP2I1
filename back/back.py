from flask import Flask, request, Blueprint, jsonify
from back.exceptions import *
from back.solver import *
import sys
sys.path.append('.')
from utils.db_utils import *

back = Blueprint("back", __name__)



@back.route('/api/solve/', methods=["GET", "POST"])
def solve():
    """
        Arguments :
            - Zone cultivable
            - Liste d'ids de graines
        Exemple de données de post :
            {
                "zone" : [ [0,0], [1,0], [1,1], [0,1] ],
                "seed_ids" : [ 5, 12, 27]
            }
    """
    global_seed_info = get_data()

    solver = Solver(request.json["zone"], request.json["seed_ids"], global_seed_info)
    sol = solver.solve()

    # sol is a list of tuples (seed_id, position), return it as json for a route
    return jsonify(sol)