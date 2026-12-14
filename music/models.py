from django.conf import settings
from django.db import models


class Artist(models.Model):
    name = models.CharField(max_length=150, unique=True)
    bio = models.TextField(blank=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Album(models.Model):
    artist = models.ForeignKey(Artist, on_delete=models.CASCADE, related_name="albums")
    title = models.CharField(max_length=200)
    release_date = models.DateField(null=True, blank=True)
    cover_image_url = models.URLField(blank=True)

    class Meta:
        ordering = ["-release_date", "title"]
        constraints = [
            models.UniqueConstraint(fields=["artist", "title"], name="unique_album_per_artist")
        ]

    def __str__(self):
        return f"{self.title} — {self.artist.name}"


class Track(models.Model):
    album = models.ForeignKey(Album, on_delete=models.CASCADE, related_name="tracks")
    title = models.CharField(max_length=200)
    track_number = models.PositiveSmallIntegerField()
    duration_seconds = models.PositiveIntegerField()

    class Meta:
        ordering = ["album", "track_number"]
        constraints = [
            models.UniqueConstraint(
                fields=["album", "track_number"], name="unique_track_number_per_album"
            )
        ]

    def __str__(self):
        return f"{self.title} — {self.album.artist.name}"


class Playlist(models.Model):
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="playlists"
    )
    name = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    tracks = models.ManyToManyField(Track, blank=True, related_name="playlists")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-updated_at"]

    def __str__(self):
        return f"{self.name} ({self.owner})"
