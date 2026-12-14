from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework.test import APITestCase

from music.models import Album, Artist, Playlist, Track


User = get_user_model()


class MusicApiTests(APITestCase):
    def setUp(self):
        self.artist = Artist.objects.create(name="Example Artist")
        self.album = Album.objects.create(artist=self.artist, title="First Album")
        self.track = Track.objects.create(
            album=self.album, title="First Track", track_number=1, duration_seconds=180
        )

    def test_catalog_is_public(self):
        response = self.client.get(reverse("track-list"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["results"][0]["artist_name"], "Example Artist")

    def test_playlist_api_requires_authentication(self):
        response = self.client.get(reverse("playlist-list"))

        self.assertEqual(response.status_code, 403)

    def test_users_only_see_and_create_their_own_playlists(self):
        owner = User.objects.create_user(username="owner", password="test-pass-123")
        other_user = User.objects.create_user(username="other", password="test-pass-123")
        private_playlist = Playlist.objects.create(owner=other_user, name="Private playlist")
        self.client.force_authenticate(user=owner)

        list_response = self.client.get(reverse("playlist-list"))
        detail_response = self.client.get(
            reverse("playlist-detail", args=[private_playlist.id])
        )
        create_response = self.client.post(
            reverse("playlist-list"),
            {"name": "Road trip", "tracks": [self.track.id]},
            format="json",
        )

        self.assertEqual(list_response.status_code, 200)
        self.assertEqual(list_response.data["count"], 0)
        self.assertEqual(detail_response.status_code, 404)
        self.assertEqual(create_response.status_code, 201)
        self.assertEqual(create_response.data["owner"], owner.username)
        self.assertEqual(create_response.data["tracks"], [self.track.id])
        self.assertFalse(Playlist.objects.filter(owner=owner, name="Private playlist").exists())
