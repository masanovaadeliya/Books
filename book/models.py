from django.db import models


class BaseModel(models.Model):
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Дата создания",
        help_text="Дата и время, когда запись была создана"
    )
    upload_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Дата обновления",
        help_text="Дата и время, когда запись была обновлена"
    )

    class Meta:
        abstract = True


class Author(BaseModel):
    full_name = models.CharField(
        max_length=255,
        verbose_name="ФИО автора",
        help_text="Полное имя автора"
    )
    birth_date = models.DateField(
        verbose_name="Дата рождения",
        help_text="Дата рождения автора"
    )
    bio = models.TextField(
        verbose_name="Биография",
        help_text="Краткая биография автора"
    )

    def __str__(self):
        return self.full_name
    
    class Meta:
        verbose_name = 'Автор'
        verbose_name_plural = 'Авторы'


class Genre(BaseModel):
    name = models.CharField(
        max_length=255,
        verbose_name="Название жанра",
        help_text="Наименование жанра"
    )

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = 'Жанр'
        verbose_name_plural = 'Жанры'


class Tag(BaseModel):
    name = models.CharField(
        max_length=255,
        verbose_name="Название тега",
        help_text="Наименование тега"
    )

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = 'Тег'
        verbose_name_plural = 'Теги'


class Book(BaseModel):
    AGE_RATING_CHOICES = [
        ('0+', '0+'),
        ('6+', '6+'),
        ('12+', '12+'),
        ('16+', '16+'),
        ('18+', '18+'),
    ]
    authors = models.ManyToManyField(
        Author,
        related_name='books',
        verbose_name="Авторы",
        help_text="Авторы книги"
    )
    title = models.CharField(
        max_length=255,
        verbose_name="Название книги",
        help_text="Название книги"
    )
    annotation = models.TextField(
        verbose_name="Аннотация",
        help_text="Краткое описание книги"
    )
    description = models.TextField(
        verbose_name="Описание",
        help_text="Подробное описание книги"
    )
    publication_year = models.IntegerField(
        verbose_name="Год публикации",
        help_text="Год публикации книги"
    )
    age_rating = models.CharField(
        choices=AGE_RATING_CHOICES,
        max_length=3,
        verbose_name="Возрастной рейтинг",
        help_text="Рекомендуемый возраст для чтения"
    )
    tags = models.ManyToManyField(
        Tag,
        related_name='books',
        verbose_name="Теги",
        help_text="Теги книги"
    )
    genres = models.ManyToManyField(
        Genre,
        related_name='books',
        verbose_name="Жанры",
        help_text="Жанры книги"
    )
    image = models.ImageField(
        upload_to='books/',
        verbose_name="Изображение", 
        help_text="Изображение книги"
    )

    file = models.FileField(
        upload_to='books/',
        verbose_name="Файл",
        help_text="Файл книги"
    )


    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = 'Книга'
        verbose_name_plural = 'Книги'
