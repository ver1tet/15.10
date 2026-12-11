# Flask MVC — Каталог фільмів (`MovieModel`)

Вебзастосунок на базі прикладу [`sunmeat/python_flask`](https://github.com/sunmeat/python_flask), у якому модель `TaskModel` замінено на модель **«Фільм»** (`Movie` / `MovieModel`) згідно з патерном MVC.

## Структура проєкту

```text
hw4_flask_movies/
├── app/
│   ├── __init__.py
│   ├── controllers/
│   │   ├── __init__.py
│   │   └── movie_controller.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── movie.py
│   └── views/
│       └── templates/
│           ├── base.html
│           └── movies/
│               └── index.html
├── screenshots/
│   ├── 01_movies_list.png
│   └── 02_movie_added.png
├── run.py
└── README.md
```

## Поля моделі `Movie`

- `title` — назва фільму
- `genre` — жанр
- `director` — режисер
- `release_year` — рік випуску
- `duration_minutes` — тривалість (у хвилинах)
- `studio` — студія
- `actors` — список акторів (`Actor`: П.І.Б. та роль)
- `watched` — статус перегляду

## Запуск

```bash
python -m pip install flask
python run.py
```

Після запуску відкрити в браузері: http://127.0.0.1:5000/

## Скріншоти роботи сайту

### Головна сторінка зі списком фільмів
![Список фільмів](./screenshots/01_movies_list.png)

### Після додавання нового фільму («Матриця»)
![Після додавання нового фільму](./screenshots/02_movie_added.png)
