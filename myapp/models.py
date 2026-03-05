from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    def __str__(self): return self.name

class Movie(models.Model):
    title = models.CharField(max_length=200)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    poster = models.ImageField(upload_to='posters/')
    video_file = models.FileField(upload_to='videos/', null=True, blank=True) # Yuklab olish uchun
    iframe_link = models.TextField(null=True, blank=True) # YouTube/Aparatdan qo'yish uchun
    rating = models.FloatField(default=0.0)
    year = models.IntegerField()
    description = models.TextField()
    views_count = models.PositiveIntegerField(default=0)
    is_featured = models.BooleanField(default=False)
    is_trending = models.BooleanField(default=False)

    def __str__(self): return self.title
from django.db import models
from django.utils.text import slugify
from django.urls import reverse

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Kategoriya nomi")
    slug = models.SlugField(unique=True, blank=True)
    icon = models.CharField(max_length=50, default="fas fa-film", help_text="FontAwesome icon klassi")

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Kategoriya"
        verbose_name_plural = "Kategoriyalar"

class Movie(models.Model):
    # Asosiy ma'lumotlar
    title = models.CharField(max_length=255, verbose_name="Kino nomi")
    original_title = models.CharField(max_length=255, blank=True, verbose_name="Original nomi")
    description = models.TextField(verbose_name="Kino haqida qisqacha")
    year = models.PositiveIntegerField(default=2024, verbose_name="Yili")
    
    # Vizual qism
    poster = models.ImageField(upload_to='posters/', verbose_name="Asosiy Poster (Vertical)")
    banner = models.ImageField(upload_to='banners/', blank=True, verbose_name="Banner (Horizontal - Hero uchun)")
    
    # Video va Audio
    video_file = models.FileField(upload_to='videos/', blank=True, null=True, verbose_name="Video fayl (Serverda)")
    video_url = models.URLField(verbose_name="Video link (External/HLS/iframe)", help_text="YouTube yoki boshqa hosting linki")
    duration = models.CharField(max_length=50, default="1h 45m", verbose_name="Davomiyligi")
    
    # Til sozlamalari
    is_uzbek = models.BooleanField(default=True, verbose_name="O'zbek tili")
    is_russian = models.BooleanField(default=False, verbose_name="Rus tili")
    is_english = models.BooleanField(default=False, verbose_name="Ingliz tili")
    subtitle_languages = models.CharField(max_length=255, blank=True, help_text="Masalan: Uzb, Rus, Eng")

    # Bog'lanishlar
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='movies')
    is_trending = models.BooleanField(default=False, verbose_name="Trenddagi kino")
    is_featured = models.BooleanField(default=False, verbose_name="Asosiy bannerda ko'rsatish")

    # Ijtimoiy tarmoqlar (Kino bilan bog'liq maxsus postlar uchun)
    tg_post_link = models.URLField(blank=True, null=True, verbose_name="Telegram Post Link")
    tiktok_embed = models.TextField(blank=True, null=True, verbose_name="TikTok Embed Code")

    # Statistika va Vaqt
    views_count = models.PositiveIntegerField(default=0)
    rating = models.DecimalField(max_digits=3, decimal_places=1, default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('movie_detail', kwargs={'pk': self.pk})

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Kino"
        verbose_name_plural = "Kinolar"