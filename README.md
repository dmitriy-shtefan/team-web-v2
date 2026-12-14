# Team Web: music streaming project

A course-sized Django REST API starter for a Spotify-like music app. It provides
a public music catalog and private playlists for signed-in users. It is a
learning-project foundation, not a production streaming service; audio hosting,
playback, and payments are intentionally out of scope.

## Stack and structure

- Django 5.2 and Django REST Framework
- SQLite for local development
- `config/`: project settings and API routes
- `music/`: artist, album, track, and playlist models, API, admin, and tests
- Django's built-in user model for authentication

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

The API is available at `http://127.0.0.1:8000/api/` and the admin at
`http://127.0.0.1:8000/admin/`. Use the browsable API login at `/api-auth/login/`
or HTTP Basic authentication for development requests. Catalog endpoints are
public; playlist endpoints require authentication and only return the current
user's playlists.

## API outline

| Endpoint | Access | Purpose |
| --- | --- | --- |
| `GET /api/artists/` | Public | Browse artists |
| `GET /api/albums/` | Public | Browse albums |
| `GET /api/tracks/` | Public | Browse tracks |
| `/api/playlists/` | Signed in | List, create, update, and delete your playlists |

Create/update a playlist with `name`, optional `description`, and optional
`tracks` (an array of track IDs). Playlist ownership is assigned from the
authenticated user, never from request data.

## One-week, two-developer course plan

- **Developer 1 — catalog:** manage artist/album/track data, seed sample records,
  add catalog search/filtering, and validate the admin workflow.
- **Developer 2 — accounts and playlists:** build signup/login UX, playlist
  editing and track management, and test ownership and access boundaries.
- **Together:** agree on API payloads on day 1; integrate and demo a complete
  browse-to-playlist flow by the end of the week. Reserve the final day for
  bug fixes, tests, and the presentation.

Suggested next steps are registration, catalog search, playlist ordering, and a
frontend. Keep migrations committed as models change.

## Tests

```bash
python manage.py test
```

## Team

Team A:
- Nikita
- Matviy

Team B:
- Mykhailo

