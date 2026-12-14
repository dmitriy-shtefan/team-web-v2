from rest_framework import serializers

from music.models import Album, Artist, Playlist, Track


class ArtistSerializer(serializers.ModelSerializer):
    class Meta:
        model = Artist
        fields = ["id", "name", "bio"]


class AlbumSerializer(serializers.ModelSerializer):
    artist_name = serializers.CharField(source="artist.name", read_only=True)

    class Meta:
        model = Album
        fields = ["id", "artist", "artist_name", "title", "release_date", "cover_image_url"]


class TrackSerializer(serializers.ModelSerializer):
    album_title = serializers.CharField(source="album.title", read_only=True)
    artist_name = serializers.CharField(source="album.artist.name", read_only=True)

    class Meta:
        model = Track
        fields = [
            "id",
            "album",
            "album_title",
            "artist_name",
            "title",
            "track_number",
            "duration_seconds",
        ]


class PlaylistSerializer(serializers.ModelSerializer):
    owner = serializers.ReadOnlyField(source="owner.username")
    tracks = serializers.PrimaryKeyRelatedField(
        many=True, queryset=Track.objects.select_related("album", "album__artist").all(), required=False
    )

    class Meta:
        model = Playlist
        fields = ["id", "owner", "name", "description", "tracks", "created_at", "updated_at"]
        read_only_fields = ["id", "created_at", "updated_at"]

    def create(self, validated_data):
        tracks = validated_data.pop("tracks", [])
        playlist = Playlist.objects.create(owner=self.context["request"].user, **validated_data)
        playlist.tracks.set(tracks)
        return playlist

    def update(self, instance, validated_data):
        tracks = validated_data.pop("tracks", None)
        instance = super().update(instance, validated_data)
        if tracks is not None:
            instance.tracks.set(tracks)
        return instance
