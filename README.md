# Tanner-Server dashboard

The front door to my home server: a Debian box (i7-8700K, 32 GB RAM, RTX 2080 Ti) running a dozen Docker services behind Caddy and Tailscale. One page answers "is everything OK, and where do I go?" It covers:
- launching media, photos, monitoring and tools,
- live CPU, memory, GPU, network and per-drive health,
- the game servers and their connect addresses.

It's built on [Homepage](https://gethomepage.dev) and extended with custom panels.

## What's here

| Path | What it is |
|---|---|
| `homepage/config/services.example.yaml` | Service groups: Infra, Monitoring, Tools, live CPU/Memory/GPU/Network & Storage panels, Media, Manga, Minecraft and other game servers, network diagram |
| `homepage/config/widgets.yaml`, `settings.yaml`, `bookmarks.yaml`, `docker.yaml` | Header widgets, tab layout and theme, bookmarks, Docker socket for container status |
| `homepage/config/custom.css` | Theme overrides |
| `homepage/images/breakdown.html` | Custom panel that reads Glances and groups CPU/memory by app (Jellyfin, Immich, game servers…) |
| `homepage/images/network.html` | Home network diagram |
| `homepage/Caddyfile` | Serves the dashboard on :3000 and proxies `/glances/*` to Glances so the custom panels can read it from the same origin |
| `homepage/make_logo.py`, `make_wallpaper.py` | Generate the logo and the wallpaper (Pillow) |
| `mockups/` | Static mockups for a fully custom replacement page (launcher + health + game hub) |

## Use it

1. Copy `homepage/config/services.example.yaml` to `homepage/config/services.yaml` and point the hosts at your own server. The real file is git-ignored.
2. Provide API keys as `HOMEPAGE_VAR_*` environment variables on the Homepage container. No keys live in these files.
3. Mount `homepage/config` and `homepage/images` into the Homepage container, and run Caddy with the `Caddyfile` in front of it.
