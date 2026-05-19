from django.db import models
from django.contrib.auth.models import User

class Genre(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название жанра")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Жанр"
        verbose_name_plural = "Жанры"


class Film(models.Model):
    title = models.CharField(max_length=255, verbose_name="Название фильма")
    description = models.TextField(verbose_name="Описание")
    poster = models.ImageField(upload_to='posters/', verbose_name="Постер/Фото")
    director = models.CharField(max_length=100, verbose_name="Режиссер")
    genres = models.ManyToManyField(Genre, verbose_name="Жанры") 
    release_year = models.PositiveIntegerField(verbose_name="Год выпуска")
    duration = models.PositiveIntegerField(verbose_name="Длительность (в минутах)")
    country = models.CharField(max_length=100, verbose_name="Страна производства")
    rating = models.FloatField(verbose_name="Рейтинг")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата добавления")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Фильм"
        verbose_name_plural = "Фильмы"


class Comment(models.Model):
    film = models.ForeignKey(Film, on_delete=models.CASCADE, related_name='comments', verbose_name="Фильм")
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Автор")
    text = models.TextField(verbose_name="Текст комментария")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.author.username} - {self.film.title}"

    class Meta:
        verbose_name = "Комментарий"
        verbose_name_plural = "Комментарии"


class VipBooking(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, verbose_name="Пользователь")
    film = models.ForeignKey(Film, on_delete=models.CASCADE, verbose_name="Фильм")
    seat_number = models.PositiveIntegerField(verbose_name="Номер VIP места")
    booked_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"VIP {self.seat_number} - {self.user.username}"

    class Meta:
        verbose_name = "VIP Бронирование"
        verbose_name_plural = "VIP Бронирования"