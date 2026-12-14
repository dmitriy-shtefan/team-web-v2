from django.contrib import admin
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from music.views import AlbumViewSet, ArtistViewSet, PlaylistViewSet, TrackViewSet

router = DefaultRouter()
router.register("artists", ArtistViewSet)
router.register("albums", AlbumViewSet)
router.register("tracks", TrackViewSet)
router.register("playlists", PlaylistViewSet, basename="playlist")

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include(router.urls)),
    path("api-auth/", include("rest_framework.urls")),
]
