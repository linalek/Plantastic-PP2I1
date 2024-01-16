function search() {
    var value = document.getElementById('search').value;
    show_items(value)
}

function clean_search() {
    document.getElementById('search').value = "";
}

function isFavoriteButtonActivate() {
    let isFavoriteButtonActivate;
    if (document.getElementById('favorites_list').src.includes('heart-solid-red.png')) {
        isFavoriteButtonActivate = true
    }
    else {
        isFavoriteButtonActivate = false
    }
    var xhr = new XMLHttpRequest();
    xhr.open('POST', '/favorites', true);
    xhr.setRequestHeader('Content-Type', 'application/json');
    xhr.send(JSON.stringify(isFavoriteButtonActivate));

    setTimeout(function() {
        location.reload()
    }, 10);
}

function handleFavorite(plant_id) {
    var xhr = new XMLHttpRequest();
    xhr.open('POST', '/favorites', true);
    xhr.setRequestHeader('Content-Type', 'application/json');
    xhr.send(JSON.stringify(plant_id));
};

function changeImage(document_id, heart_image_name) {
    let heartImage = document.getElementById(document_id);
    let heartImageName;

    if (heartImage.src.includes(heart_image_name)) {
        heartImageName = 'heart-solid-red.png'
    } else {
        heartImageName = heart_image_name
    }
    heartImage.src = `front/static/img/${heartImageName}`;
}

function handleItemFavorite(document_id, heart_image_name) {
    changeImage(document_id, heart_image_name)

    plant_id = document_id.split('_')[1]
    handleFavorite(plant_id)
}

function detail(plant) {
    window.location.href = '/detail/' + plant;
}

function select(plant){
    window.location.href = "/select/" + plant;
}

function unselect(plant){
    window.location.href = "/unselect/" + plant;

}
