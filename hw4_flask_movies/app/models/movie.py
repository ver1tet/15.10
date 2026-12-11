from dataclasses import dataclass, field
from typing import List


@dataclass
class Actor:
    full_name: str
    role: str


@dataclass
class Movie:
    id: int
    title: str
    genre: str
    director: str
    release_year: int
    duration_minutes: int
    studio: str
    actors: List[Actor] = field(default_factory=list)
    watched: bool = False


class MovieModel:
    def __init__(self) -> None:
        self._movies: List[Movie] = []
        self._next_id = 1
        self._seed_initial_movies()

    def _seed_initial_movies(self) -> None:
        self.add_movie(
            title="Початок (Inception)",
            genre="Наукова фантастика / Трилер",
            director="Крістофер Нолан",
            release_year=2010,
            duration_minutes=148,
            studio="Warner Bros. Pictures",
            actors=[
                Actor("Леонардо Ді Капріо", "Домінік Кобб"),
                Actor("Джозеф Гордон-Левітт", "Артур"),
                Actor("Елліот Пейдж", "Аріадна"),
            ],
            watched=True,
        )
        self.add_movie(
            title="Інтерстеллар (Interstellar)",
            genre="Наукова фантастика / Драма",
            director="Крістофер Нолан",
            release_year=2014,
            duration_minutes=169,
            studio="Paramount Pictures",
            actors=[
                Actor("Меттью Макконагі", "Джозеф Купер"),
                Actor("Енн Гетевей", "Амелія Бренд"),
                Actor("Джессіка Честейн", "Мерфі Купер"),
            ],
            watched=False,
        )
        self.add_movie(
            title="Тіні забутих предків",
            genre="Драма / Поетичне кіно",
            director="Сергій Параджанов",
            release_year=1964,
            duration_minutes=97,
            studio="Кіностудія імені Олександра Довженка",
            actors=[
                Actor("Іван Миколайчук", "Іван Палійчук"),
                Actor("Лариса Кадочникова", "Марічка Гутенюк"),
            ],
            watched=False,
        )

    def add_movie(
        self,
        title: str,
        genre: str,
        director: str,
        release_year: int,
        duration_minutes: int,
        studio: str,
        actors: List[Actor],
        watched: bool = False,
    ) -> bool:
        clean_title = title.strip()
        clean_genre = genre.strip()
        clean_director = director.strip()
        clean_studio = studio.strip()

        if not (clean_title and clean_genre and clean_director and clean_studio):
            return False
        if release_year < 1888 or duration_minutes <= 0:
            return False

        movie = Movie(
            id=self._next_id,
            title=clean_title,
            genre=clean_genre,
            director=clean_director,
            release_year=release_year,
            duration_minutes=duration_minutes,
            studio=clean_studio,
            actors=actors,
            watched=watched,
        )
        self._movies.append(movie)
        self._next_id += 1
        return True

    def get_all_movies(self) -> List[Movie]:
        return self._movies.copy()

    def mark_watched(self, movie_id: int) -> bool:
        for movie in self._movies:
            if movie.id == movie_id:
                movie.watched = True
                return True
        return False

    def delete_movie(self, movie_id: int) -> bool:
        before = len(self._movies)
        self._movies = [m for m in self._movies if m.id != movie_id]
        return len(self._movies) < before
