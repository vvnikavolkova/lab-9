function addProject(){
    let title = document.getElementById('title').value
    let link = document.getElementById('link').value

    fetch(
        '/add',  
        {
            method: 'post',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({'title': title, 'link': link})
        }
    ).then(() => {
        window.location.reload()
    })
}

function deleteProject(el){
    let id = el.dataset.id

    fetch('/delete/' + id, {
        method: 'DELETE'
    }).then(() => {
        window.location.reload()
    })
}

function clearProjects(){

    fetch('/clear', {
        method: 'DELETE'
    }).then(() => {
        window.location.reload()
    })
}