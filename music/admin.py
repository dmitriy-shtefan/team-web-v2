from django.contrib import admin

from music.models import Album, Artist, Playlist, Track


@admin.register(Artist)
class ArtistAdmin(admin.ModelAdmin):
    search_fields = ["name"]


@admin.register(Album)
class AlbumAdmin(admin.ModelAdmin):
    list_display = ["title", "artist", "release_date"]
    list_filter = ["artist"]
    search_fields = ["title", "artist__name"]


@admin.register(Track)
class TrackAdmin(admin.ModelAdmin):
    list_display = ["title", "album", "track_number", "duration_seconds"]
    list_filter = ["album__artist"]
    search_fields = ["title", "album__title", "album__artist__name"]


@admin.register(Playlist)
class PlaylistAdmin(admin.ModelAdmin):
    list_display = ["name", "owner", "updated_at"]
    search_fields = ["name", "owner__username"]
