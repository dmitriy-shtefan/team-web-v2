from rest_framework import permissions, viewsets

from music.models import Album, Artist, Playlist, Track
from music.serializers import AlbumSerializer, ArtistSerializer, PlaylistSerializer, TrackSerializer


class ArtistViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Artist.objects.all()
    serializer_class = ArtistSerializer


class AlbumViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Album.objects.select_related("artist").all()
    serializer_class = AlbumSerializer


class TrackViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Track.objects.select_related("album", "album__artist").all()
    serializer_class = TrackSerializer


class PlaylistViewSet(viewsets.ModelViewSet):
    serializer_class = PlaylistSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Playlist.objects.filter(owner=self.request.user).prefetch_related("tracks")
