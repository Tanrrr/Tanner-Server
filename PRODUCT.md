# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

delegated: a small custom static page (HTML/CSS/JS) served from the home server itself, later wired to live data from the services' own APIs (Uptime Kuma, Immich, Jellyfin, AMP) through a tiny backend or proxy. Current phase is a mockup with realistic placeholder data.

## Users

One user: Tanner, the server's owner, a computer science student. Opens it on his desktop PC at home or on his phone over Tailscale. Nobody else uses it.

## Product Purpose

The front door to "Tanner-Server", a home Debian box. One page that does three jobs equally:
1. **Launcher:** one click into Jellyfin, Immich, Uptime Kuma, the AMP game panel, and Samba shares.
2. **Health at a glance:** is anything down, how busy are the CPU/GPU, how full are the drives, how long has it been up.
3. **Game server hub:** which game servers are running, player counts, and their connect addresses ready to copy.

Success: opening it answers "is everything OK and where do I go" in a few seconds, without visiting each service.

## Positioning

Built for this specific machine and owner, not a generic dashboard: it knows the actual services, hardware, and game servers on this box and their quirks (for example the network port that is stuck at 100 Mb/s and the slow old 1 TB drive).

## Operating Context

- Reached at `http://192.168.1.122` on the home network, or `http://tanner-server` over Tailscale from anywhere.
- Hardware: Intel i7-8700K (6 cores / 12 threads), 32 GB RAM, NVIDIA RTX 2080 Ti (11 GB, shared by Jellyfin transcoding and Immich AI), 500 GB SSD (system), 1 TB HDD at /mnt/hdd1 (Movies, Immich photos; old and slow), 2 TB HDD at /mnt/hdd2 (TV Shows). Network link currently 100 Mb/s due to a faulty onboard port.
- Services: Jellyfin (:8096), Immich (:2283), Uptime Kuma (:3001, 9 monitors, alerts to Discord), AMP game panel (:8080), Samba shares (hdd1, hdd2).
- Game servers (via AMP): Minecraft — Craft to Exile 2, Star Technology, Prominence II (ports 25565–25567); CS2 Surf (27016); Palworld (8211/udp, often stopped).

## Capabilities and Constraints

- Owner-only, but reachable on the LAN and Tailnet; the page itself must not expose credentials or API keys to the browser in the real build.
- Undecided: whether the real build adds actions (start/stop game servers, restart containers) or stays read-only plus links.

## Evidence on Hand

Real names, ports, hardware, and service list above. No live data feed exists yet; the mockup uses plausible placeholder numbers and must not present them as real readings.

## Product Principles

1. Status before decoration: a problem must be visible within a glance.
2. Specific to this box: real service names, real ports, real hardware, no generic filler tiles.
3. One page, three jobs, equal weight: launcher, health, and games all live above the fold on desktop.
4. Works on a phone over Tailscale as well as on the desktop.
