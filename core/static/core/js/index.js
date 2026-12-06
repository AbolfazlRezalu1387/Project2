console.log("hello world")

function getCsrfToken() {
    const csrftoken = document.querySelector("[name=csrfmiddlewaretoken]").value
    return csrftoken
}

let currentSearch = ""
let currentPage = 1

async function loadTasks(search = currentSearch, page = currentPage) {
    const list = document.querySelector("#task-list")
    let div_errors = document.getElementById("form-error")
    div_errors.innerHTML = ""
    list.textContent = "loading tasks ..."
    currentSearch = search
    currentPage = page

    try {
        const response = await fetch(`/api/tasks/?search=${encodeURIComponent(search)}&page=${page}`)

        if (response.status === 404 && page > 1) {
            return loadTasks(currentSearch, page - 1)
        }

        if (!response.ok) {
            const error = Error(response.status)
            throw error
        }
        const data = await response.json()
        renderTasks(data.results)
        renderPagination(data.count)
    }
        catch (error) {
            let div_errors = document.getElementById("form-error")
            div_errors.textContent = error
        }
}

function renderPagination(count) {
    const totalPage = Math.ceil(count / 3)
    const box = document.querySelector("#pagination")
    box.innerHTML = ""


    for (let i = 1; i <= totalPage; i++) {
        let button = document.createElement("button")
        button.textContent = i
        button.classList.add("btn")
        if (i === currentPage) {
            button.classList.add("btn-primary")
        }
        else {
            button.classList.add("btn-outline-primary")
        }
        button.addEventListener("click", () => {
            loadTasks(currentSearch, i)
        })
        box.appendChild(button)
    }
}

const search_input = document.getElementById("search-input")
search_input.addEventListener("input", () => {
    let value = search_input.value
    loadTasks(value)
})

function renderTasks(tasks) {
    const list = document.querySelector("#task-list")
    list.textContent = "loading tasks ..."
    list.innerHTML = ""
    if (tasks.length == 0) {
        let li = document.createElement("li")
        li.textContent = "you not have task"
        return list.appendChild(li)
    }
    for (const task of tasks) {
        let li = document.createElement("li")
        li.classList.add("d-flex", "justify-content-between", "align-items-center")
        let button_edit = document.createElement("button")
        button_edit.textContent = "Edit"
        button_edit.classList.add("btn", "btn-success")
        let button_delete = document.createElement("button")
        button_delete.textContent = "Delete"
        button_delete.classList.add("btn", "btn-primary")
        li.textContent = `Title: ${task.title}, Status: ${task.status}`
        let div = document.createElement("div")
        div.classList.add("d-flex", "gap-2")
        div.appendChild(button_edit)
        div.appendChild(button_delete)
        li.appendChild(div)
        list.appendChild(li)

        button_edit.addEventListener("click", () => {
            updateTask(task.id, {"status": "completed"})
        })
        button_delete.addEventListener("click", () => {
            deleteTask(task.id)
        })
    }
}

loadTasks()

async function createTask(title) {
    const csrftoken = getCsrfToken()

    const response = await fetch("/api/tasks/", {method: "POST", headers: {"Content-Type": "application/json", "X-CSRFToken": csrftoken}, body: JSON.stringify({"title": title})})

    if (!response.ok) {
        const errors = await response.json()
        let div_errors = document.getElementById("form-error")
        div_errors.textContent = `${errors.title}`
    }

    loadTasks()
}

const btn_submit = document.getElementById("btn_csrf")
let title_csrf = document.getElementById("title")

btn_submit.addEventListener("click", (show) => {
    show.preventDefault()
    let value_csrf = title_csrf.value
    createTask(value_csrf)
    title_csrf.value = ""
})

async function updateTask(id, data) {
    const csrftoken = getCsrfToken()
    const response = await fetch(`/api/tasks/${id}/`, {
        method: "PATCH",
        headers: {"Content-Type": "application/json", "X-CSRFToken": csrftoken},
        body: JSON.stringify(data)
    })

    if (!response.ok) {
        const error = await response.json()
        let div_errors = document.getElementById("form-error")
        div_errors.textContent = `${error.title}`
        console.log(error)
    }

    loadTasks()
}

async function deleteTask(id) {
    const csrftoken = getCsrfToken()
    const response = await fetch(`/api/tasks/${id}/`, {
        method: "DELETE",
        headers: {"Content-Type": "application/json", "X-CSRFToken": csrftoken}
    })

    if (response.ok) {
        loadTasks()
    }
}