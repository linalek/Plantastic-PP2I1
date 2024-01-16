from typing import List
from math import sqrt, floor, pi, cos, sin

"""
    CHANGE THIS
"""

DEBUG_QT = False # To enable or disable the visualisation to debug

if __name__ == "__main__":
    from exceptions import *
    if DEBUG_QT:
        from visualisation import *
else:
    from back.exceptions import *
    if DEBUG_QT:
        from back.visualisation import *


"""
    This file will contain the class to initialize a solver
"""
DEBUG_INFOS = {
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
    "influence": 10,
    "private": 10,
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
    "influence": 10,
    "private": 5,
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

def get_seed_information(seed_info, seed: int):
    """
        TODO : Will connect to a DB to get those infos
        Ressources :
            - https://notrevraienature.com/2019/09/04/polyculture-et-compagnonnage-des-plantes/
            - https://www.rustica.fr/maladies-et-parasites/associations-potager,7810.html
            - https://jardinage.lemonde.fr/dossier-68-association-plantes-jardin-technique-compagnonnage.html
            - https://www.jardiland.com/conseils-idees/combien-de-plants-mettre-carre-potager#combien-de-plants-par-carre-potager
    """

    try:
        return seed_info[seed]
    except:
        raise SeedMissing(seed)


class Solver:
    def __init__(self, area, seeds: List[int], global_seed_information: dict = DEBUG_INFOS, scatter_preference: str = "far",):
        print(f"Solving {area=} and {seeds=}")
        self.area = area
        self.seeds = seeds
        self.seed_informations = {}
        
        if scatter_preference not in ["close", "far"]:
            scatter_preference = "close"
            raise WrongScatterPref(scatter_preference)
        
        self.scatter_preference = scatter_preference

        self.sim_to_display = []
    
        for s in self.seeds:
            try:
                self.seed_informations[s] = get_seed_information(global_seed_information,s)
            except SeedMissing as s:
                print(s)

        self.indexes_in_area = self.point_inside_polygon(self.area, False)
        self.algo_origin = sorted(self.indexes_in_area)[(len(self.indexes_in_area)-1)//2]
        print(self.algo_origin)

        if DEBUG_QT:
            self.app = QApplication(sys.argv)
            self.window = VisualDebug()
            self.debug_content = Communicate()
            self.debug_content.update_visual.connect(self.window.updateContent)
        
            self.timer = QTimer()
            self.timer.timeout.connect(self.emit_update)
            self.timer.start(100)  # Émet un signal toutes les 100 ms

    def point_inside_polygon(self, polygon, with_edges=True):
        def est_dans_polygone(x, y):
            count = 0
            for i in range(len(polygon)):
                x1, y1 = polygon[i]
                x2, y2 = polygon[(i + 1) % len(polygon)]
    
                if ((y1 < y and y2 >= y) or (y2 < y and y1 >= y)) and (x1 <= x or x2 <= x):
                    if x1 + (y - y1) / (y2 - y1) * (x2 - x1) < x:
                        count += 1
    
            return count % 2 != 0 if with_edges else count % 2 == 1
    
        min_x = min(point[0] for point in polygon)
        max_x = max(point[0] for point in polygon)
        min_y = min(point[1] for point in polygon)
        max_y = max(point[1] for point in polygon)
    
        points_inside = []
        for y in range(min_y + 1, max_y):
            for x in range(min_x + 1, max_x):
                if est_dans_polygone(x, y):
                    points_inside.append((x, y))
    
        return points_inside

    def emit_update(self):
        format_plants = [(s, self.seed_informations[s]["name"], pos, self.seed_informations[s]["influence"], self.seed_informations[s]["private"]) for s, pos in self.sim_to_display]
        self.debug_content.update_visual.emit(self.area, format_plants)
        
    def is_seed_in_radius(self,s_x,s_y,d_x,d_y,radius):
        return sqrt( (s_x - d_x) ** 2 + (s_y - d_y) ** 2 ) <= radius

    def distance_point_segment(self, x, y, p):
        def distance(x1, y1, x2, y2):
            return sqrt((x2 - x1)**2 + (y2 - y1)**2)

        def dot_product(v1, v2):
            return v1[0] * v2[0] + v1[1] * v2[1]

        def closest_point_on_segment(px, py, x1, y1, x2, y2):
            segment_vector = [x2 - x1, y2 - y1]
            point_vector = [px - x1, py - y1]

            segment_length = distance(x1, y1, x2, y2)

            if segment_length == 0:
                return x1, y1

            segment_direction = [segment_vector[0] / segment_length, segment_vector[1] / segment_length]

            dot = dot_product(segment_direction, point_vector)

            if dot <= 0:
                return x1, y1
            if dot >= segment_length:
                return x2, y2

            closest_point = [x1 + segment_direction[0] * dot, y1 + segment_direction[1] * dot]
            return closest_point[0], closest_point[1]

        shortest_distance = float('inf')

        for i in range(len(p)):
            x1, y1 = p[i]
            x2, y2 = p[(i + 1) % len(p)]

            closest_x, closest_y = closest_point_on_segment(x, y, x1, y1, x2, y2)
            dist = distance(x, y, closest_x, closest_y)

            if dist < shortest_distance:
                shortest_distance = dist

        return shortest_distance
        
    def get_circle_indexes(self, s_x, s_y, private, radius, subd):
        """
            oui
        """

        pts = [(s_x + floor(radius*cos(2*k*pi/subd)), s_y + floor(radius*sin(2*k*pi/subd))) for k in range(subd)]
        valids = [ (x,y) for x,y in pts if (x,y) in self.indexes_in_area and self.distance_point_segment(x,y,self.area) >=  private]
        valids.sort(key=lambda pos : sqrt( (self.algo_origin[0]-pos[0])**2 + (self.algo_origin[1]-pos[1])**2) ) # On veut tourner autour du centre pour que ce soit joli
        return valids

    def get_init_disps(self, subd=4):
        """
            Trouve les dispositions de plantes respectant les règles "likes" et "dislikes"
            Pour faire quelque chose de "joli", on va partir du centre, et essayer d'ajouter les plantes pour éviter que ca fasse des configurations "lignes droites"
        """
        disps = []
        S = len(self.seeds)
        #print(f"{self.indexes_in_area=}")
        def _genere_voisins(temp, remaining):
            # Objectif : placer la i^e graine partout où on peut : Ne pas être dans une zone 'private' ni dans l'influence d'une plante 'dislike' (que la graine dislike ou qu'une autre graine dislike la i^e graine)
            #print(f"{remaining=}")
            indexes = set()

            if temp == []:
                indexes = { self.algo_origin } # On part du milieu

            for s, pos in temp:
                if self.scatter_preference == "close":
                    pts = self.get_circle_indexes(pos[0], pos[1], self.seed_informations[s]["private"], self.seed_informations[s]["private"], subd)
                elif self.scatter_preference == "far":
                    pts = self.get_circle_indexes(pos[0], pos[1], self.seed_informations[s]["private"], self.seed_informations[s]["influence"], subd)
                for pt in pts:
                    if pt in self.indexes_in_area:
                        indexes.add(pt)

            #print(f"{indexes=}")
            for i in range(len(remaining)):
                temp_remaining = remaining.copy()
                n = temp_remaining.pop(i)

                for (x,y) in indexes:
                    ok = True
                    for s, pos in temp:
                        if self.is_seed_in_radius(x,y, pos[0], pos[1], self.seed_informations[s]["private"]):
                            ok = False
                            break
                        if s in self.seed_informations[n]["dislikes"]:
                            if self.is_seed_in_radius(x,y, pos[0], pos[1], self.seed_informations[s]["influence"]):
                                ok = False
                                break
                        if n in self.seed_informations[s]["dislikes"]:
                            if self.is_seed_in_radius(pos[0],pos[1], x, y, self.seed_informations[n]["influence"]):
                                ok = False
                                break
                    if ok:
                        #print("aled")
                        yield temp + [(n, [x,y])], temp_remaining
                    
        # Approche avec backtracking -> Exhaustif, coupe les branches plus vite
        def _explore(temp, remaining):
            # temp est la solution partielle; i est un index allant de 0 à len(self.seeds) - 1
            self.sim_to_display = temp
            if remaining == []:
                disps.append(temp)
                return True# hack to make algo way faster but not "real"
            else:
                for voisin, temp_remaining in _genere_voisins(temp, remaining): # genere_voisin génère des voisins /!\ VALIDE /!\
                    res = _explore(voisin, temp_remaining)
                    if res:
                        return True

                    

        _explore([], self.seeds)
        return disps
        
    def run_simulation(self, sim):
        #for _ in range(500):
        #    self.sim_to_display = sim
        self.sim_to_display = sim
        return sim

    def get_border_score(self, sim):
        """
            Prend seulement en compte les bordures
            Manière de compter "simple" :
                - Si "like" dans zone d'influence : +1
                - Si "dislike" dans zone d'influence : -1
            On fait un double for donc on va compter 2 fois chaque lien, MAIS PAS GRAVE vu qu'on a le meme coeff (+1 / -1)
        """
        score = 0
        for (s, pos) in sim:
            touching = []
        
            x = pos[0]
            y = pos[1]
            r = self.seed_informations[s]["influence"]

            for (temp_s, temp_pos) in sim:
                temp_x = temp_pos[0]
                temp_y = temp_pos[1]
                temp_r = self.seed_informations[temp_s]["influence"]

                if sqrt((temp_y - y) ** 2 + (temp_x - x)**2) <= r + temp_r:
                    touching.append(temp_s)

            for q in touching:
                if q in self.seed_informations[s]["likes"]:
                    score += 1
                elif q in self.seed_informations[s]["dislikes"]:
                    score -= 1
        return score
        
    def get_score(self, sim):
        return self.get_border_score(sim) # Pour l'instant
    

    def solve(self):
        # Une simulation c'est une LISTE de TUPLES (seed_id, [pos_x, pos_y])
        possible_initial_dispositions = self.get_init_disps()
        print(possible_initial_dispositions)
        best_score = None
        best_sim = None
        final = None
        
        for initial in possible_initial_dispositions:
            
            final = self.run_simulation(initial)
            score = self.get_score(final)
            print(score)
            if not best_score:
                best_score = score
                best_sim = final.copy()
            elif score > best_score:
                best_score = score
                best_sim = final.copy()

        self.sim_to_display = best_sim
        return best_sim
        

if __name__ == "__main__":
    solver = Solver([[15, 7], [249, 6], [250, 193], [17, 193]], [9, 6])
    result = solver.solve()
    if DEBUG_QT:
        sys.exit(solver.app.exec_())
