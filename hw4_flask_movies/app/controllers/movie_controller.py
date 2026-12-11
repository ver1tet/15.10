from typing import List

from flask import flash, redirect, render_template, request, url_for

from app.models.movie import Actor, MovieModel


class MovieController:
    def __init__(self) -> None:
        self.model = MovieModel()

    @staticmethod
    def _parse_actors(raw_actors: str) -> List[Actor]:
        """Парсить рядки формату 'П.І.Б. - Роль' (через кому або з нового рядка)."""
        actors: List[Actor] = []
        entries = [
            chunk.strip()
            for line in raw_actors.splitlines()
            for chunk in line.split(",")
            if chunk.strip()
        ]
        for entry in entries:
            if " — " in entry:
                full_name, role = entry.split(" — ", 1)
            elif " - " in entry:
                full_name, role = entry.split(" - ", 1)
            elif "—" in entry:
                full_name, role = entry.split("—", 1)
            elif "-" in entry:
                full_name, role = entry.split("-", 1)
            else:
                full_name, role = entry, "Головна роль"
            if full_name.strip():
                actors.append(Actor(full_name=full_name.strip(), role=role.strip() or "Роль не вказана"))
        return actors

    def index(self):
        movies = self.model.get_all_movies()
        return render_template("movies/index.html", movies=movies)

    def store(self):
        title = request.form.get("title", "").strip()
        genre = request.form.get("genre", "").strip()
        director = request.form.get("director", "").strip()
        studio = request.form.get("studio", "").strip()
        actors_raw = request.form.get("actors", "").strip()

        try:
            release_year = int(request.form.get("release_year", "0"))
            duration_minutes = int(request.form.get("duration_minutes", "0"))
        except ValueError:
            flash("Рік випуску та тривалість мають бути цілими числами!", "error")
            return redirect(url_for("index"))

        actors = self._parse_actors(actors_raw)
        if not actors:
            flash("Додайте хоча б одного актора у форматі «П.І.Б. - Роль»!", "error")
            return redirect(url_for("index"))

        if self.model.add_movie(
            title=title,
            genre=genre,
            director=director,
            release_year=release_year,
            duration_minutes=duration_minutes,
            studio=studio,
            actors=actors,
        ):
            flash(f"Фільм «{title}» успішно додано!", "success")
        else:
            flash("Заповніть усі поля коректно (рік від 1888, тривалість > 0).", "error")

        return redirect(url_for("index"))

    def mark_watched(self, movie_id: int):
        if self.model.mark_watched(movie_id):
            flash("Фільм позначено як переглянутий!", "success")
        else:
            flash("Фільм не знайдено.", "error")
        return redirect(url_for("index"))

    def delete(self, movie_id: int):
        if self.model.delete_movie(movie_id):
            flash("Фільм видалено зі списку!", "success")
        else:
            flash("Фільм не знайдено.", "error")
        return redirect(url_for("index"))
