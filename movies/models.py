from django.db import models

# Create your models here.
genres=[
    ('Action','Action'),('Adventure','Adventure'),
    ('Comedy','Comedy'),('Drama','Drama'),
    ('Horror','Horror'),('Romance','Romance'),
    ('Sci-Fi','Sci-Fi'),('Thriller','Thriller'),
    ('Animation','Animation'),('Documentary','Documentary'),
    ('Fantasy','Fantasy'),('Mystery','Mystery'),
    ('Crime','Crime'), ('Family','Family'),
]

languages=[('English','English'),('Hindi','Hindi'),('Kannada','Kannada'),
           ('Telugu','Telugu'),('Tamil','Tamil'),
           ('Malayalam','Malayalam'),('Bengali','Bengali'),
           ('Punjabi','Punjabi'),('Gujarati','Gujarati'),
           ('Marathi','Marathi'),('Urdu','Urdu'),]

class Movie(models.Model):
    title = models.CharField(max_length=100)
    release_date = models.DateField(blank=True, null=True)
    genre = models.CharField(max_length=50, choices=genres, blank=True, null=True)
    language = models.CharField(max_length=50, choices=languages, blank=True, null=True)
    duration = models.PositiveIntegerField(help_text="Duration in minutes", blank=True, null=True)
    synopsis = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=[('Upcoming', 'Upcoming'), ('Released', 'Released')],  blank=True, null=True)
    trailer_url = models.URLField(max_length=200, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    movie_image = models.ImageField(upload_to='movies/', blank=True, null=True)
    slug = models.CharField(max_length=2000, unique=True, blank=True, null=True)

    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        self.slug = '-'.join((self.title + ' ' + str(self.release_date) + ' ' + self.genre + ' ' + self.language).split())
        super().save(*args, **kwargs)


class Cast (models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='casts')
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=100, blank=True, null=True)
    image = models.ImageField(upload_to='casts/', blank=True, null=True)
    
    
