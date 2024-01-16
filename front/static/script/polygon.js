let canvas = new fabric.Canvas('canvas');
let gridSize = 3; // Taille de la grille
let radiusSize = 8; // Taille des cercles
let points = [];
let gridVisible;

// Dessine la grille
const createGrid = () => {
    for (let i = 0; i < canvas.width; i += gridSize) {
        canvas.add(new fabric.Line([i, 0, i, canvas.height], { type: 'line', stroke: '#ccc', selectable: false }));
    }
    for (let i = 0; i < canvas.height; i += gridSize) {
        canvas.add(new fabric.Line([0, i, canvas.width, i], { type: 'line', stroke: '#ccc', selectable: false }));
    }

    // Add rulers on the top and the left on the canvas : 1 cell = 1cm
    for (let i = 0; i < canvas.width; i += gridSize*15) {
        canvas.add(new fabric.Line([i, 0, i, 10], { type: 'line', stroke: '#000', selectable: false }));
        canvas.add(new fabric.Text(i.toString(), { left: i, top: 10, fontSize: 14, selectable: false }));
    }
    for (let i = 0; i < canvas.height; i += gridSize*15) {
        canvas.add(new fabric.Line([0, i, 10, i], { type: 'line', stroke: '#000', selectable: false }));
        canvas.add(new fabric.Text(i.toString(), { left: 10, top: i, fontSize: 14, selectable: false }));
    }


    gridVisible = true
}

const resetGrid = () => {
    // Supprime tous les objets du canevas
    canvas.clear();

    // Redessine la grille
    createGrid();

    // Réinitialise le tableau des points
    points = [];

    // Supprime le polygone dans le cookie
    addOrUpdateCookie('polygonData', '')
    console.log(points);
}

const drawPolygon = (points) => {
    // Assurez-vous d'avoir au moins 3 points pour former un polygone
    if (points.length >= 6) {
        // Crée un tableau de points pour le polygone
        let polygonPoints = [];
        for (let i = 0; i < points.length; i += 2) {
            polygonPoints.push({ x: points[i], y: points[i + 1] });
        }

        // Dessine le polygone
        let polygon = new fabric.Polygon(polygonPoints, {
            fill: 'rgba(0, 86, 27, 0.25)', // Couleur de remplissage du polygone
            stroke: 'rgb(0, 86, 27)', // Couleur de la bordure du polygone
            strokeWidth: 2, // Épaisseur de la bordure
            selectable: false,
        });

        // Ajoute le polygone au canevas
        canvas.clear().add(polygon);
        gridVisible = false;
        // addCircle(300, 300) // TEST, A ENLEVER
    }
}

canvas.on('mouse:down', function (options) {
    if (gridVisible) {
        let pointer = canvas.getPointer(options.e);
        let coords = [
            Math.round(pointer.x / gridSize) * gridSize,
            Math.round(pointer.y / gridSize) * gridSize
        ];

        console.log(coords, points, document.cookie);

        togglePoint(coords[0], coords[1]);
    }
});

const togglePoint = (x, y) => {
    let index = points.indexOf(x);

    if (index !== -1 && points[index + 1] === y) {
        // Supprimer le point s'il existe
        removePoint(x, y);
    } else {
        // Ajouter le point s'il n'existe pas
        addPoint(x, y);
    }
}

const addPoint = (x, y) => {
    coords = [
        Math.round(x / gridSize) * gridSize,
        Math.round(y / gridSize) * gridSize
    ];
    points.push(coords[0], coords[1]);
    addCircle(coords[0], coords[1]);
}

const removePoint = (x, y) => {
    let index = points.indexOf(x);
    points.splice(index, 2);

    // Trouver le cercle correspondant et le retirer du canvas
    let circleToRemove = canvas.getObjects().find(obj => (obj.left === x - radiusSize) && (obj.top === y - radiusSize));
    canvas.remove(circleToRemove);
}

const addCircle = (x, y) => {
    let circle = new fabric.Circle({
        left: x - radiusSize,
        top: y - radiusSize,
        radius: radiusSize,
        fill: 'rgb(0, 86, 27)',
        selectable: false,
    });

    canvas.add(circle);
}

const drawPlant = (seed_id, x, y) => {
    let circle = new fabric.Circle({
        left: x - radiusSize,
        top: y - radiusSize,
        radius: radiusSize,
        fill: 'rgb(0, 86, 27)',
        selectable: false,
    });

    let text = new fabric.Text(seed_id.toString(), {
        left: x,
        top: y,
        fontSize: 14,
        textAlign: 'center',
        originX: 'center',
        originY: 'center',
        fill: '#fff',
        selectable:false
    });

    let group = new fabric.Group([circle, text], {
        left: x,
        top: y,
        selectable:false
    });

    canvas.add(group);
}


const getPolygon = () => {
    drawPolygon(points);

    // Utilise la fonction pour ajouter ou mettre à jour le cookie
    addOrUpdateCookie('polygonData', points)

    // Envoie les points au serveur Flask
    fetch('/get_polygon', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ points: points }),
    })
    .then(response => response.json())
    .then(data => console.log(data))
    .catch(error => console.error('Error:', error));


}

createGrid();

function getCookie(cname) {
    let name = cname + "=";
    let decodedCookie = decodeURIComponent(document.cookie);
    let ca = decodedCookie.split(';');
    for(let i = 0; i <ca.length; i++) {
      let c = ca[i];
      while (c.charAt(0) == ' ') {
        c = c.substring(1);
      }
      if (c.indexOf(name) == 0) {
        return c.substring(name.length, c.length);
      }
    }
    return "";
  }
// polygonData is the cookie polygonData
let polygonData = getCookie('polygonData');
if (polygonData) {
    polygonPoints = polygonData.split(',').map(function(coord) {
        return parseInt(coord);
    });
    drawPolygon(polygonPoints);
    points = Object.values(polygonPoints);
}

function addOrUpdateCookie(cookieName, cookieValue) {
    document.cookie = cookieName + "=" + cookieValue + "; path=/";
}

function getPlantSelected(list_plant){
    list_plant = list_plant.substring(1, list_plant.length - 1).split(',').map(function(plant_id) {
        return plant_id.trim();
    });

    list_plant_updated = []

    for (const p of list_plant){

        const input = document.getElementById('input_' + p );
        for (let i = 0; i< input.value ; i++){
            list_plant_updated.push(parseInt(p))
        }
    }

    

    return list_plant_updated
}


inputs = document.querySelectorAll('input');

// Boucle à travers chaque input et ajoute un écouteur d'événements
inputs.forEach(function(input) {
   input.addEventListener('change', function() {
        list_plant = document.getElementById('plant-button').dataset.plant
        document.getElementById("number").innerText = getPlantSelected(list_plant).length
   });
});

function displaySolution(data) {
    console.log(data)
    for (let i = 0; i < data.length; i++) {
        let seed_id = data[i][0];
        let coordinates = data[i][1];

        coordinates = [
            Math.round(coordinates[0] / gridSize) * gridSize * gridSize,
            Math.round(coordinates[1] / gridSize) * gridSize * gridSize
        ];
        console.log(seed_id, coordinates);
        plantName = document.querySelector('div.item#plant_'+ seed_id + ' p').textContent;
        drawPlant(plantName, coordinates[0], coordinates[1]);
    }
}

function runAlgo(){
    list_plant = document.getElementById('plant-button').dataset.plant
    list_plant_updated = getPlantSelected(list_plant)

    // Supposons que 'points' est un tableau contenant des coordonnées x, y
    let polygon_points = [];
    for (let i = 0; i < points.length - 1; i += 2) {
        polygon_points.push([Math.floor(points[i] / 3), Math.floor(points[i + 1] / 3)]);
    }
    console.log('iciiiiiiiiiiiiiiiii')
    fetch('/api/solve/', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ "zone": polygon_points, "seed_ids":list_plant_updated }),
    })
    .then(response => response.json())
    .then(data => displaySolution(data))
    .catch(error => console.error('Error:', error));
}