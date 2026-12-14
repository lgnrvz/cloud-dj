# Graph Report - cloud-dj  (2026-12-14)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 263 nodes · 488 edges · 33 communities (13 shown, 20 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS · INFERRED: 2 edges (avg confidence: 0.85)
- Token cost: 1,470 input · 2,072 output

## Graph Freshness
- Built from commit: `8b60177e`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Admin Authentication and Security
- Track Playback and Auto-DJ
- Admin Settings and Loved Songs
- Cloud-DJ README Documentation
- YouTube URL and Title Fetching
- Video Cache and Muxing
- Windows Installer Script
- Server System Stats
- Install Script Logging
- Audio Loudness Normalization
- Chat and Reaction Handling
- Direct Video Playback
- HLS Segment Proxy
- No-Cache Page Headers
- Windows Build Workflow
- Queue Audio Streaming
- Public File Downloads
- Commit Context Injection
- Song Suggestions and Genre Lookup
- Backup Shell Script

## God Nodes (most connected - your core abstractions)
1. `get_db()` - 50 edges
2. `advance()` - 12 edges
3. `_enrich_now()` - 11 edges
4. `set_now_playing()` - 11 edges
5. `get_next_pending()` - 10 edges
6. `get_setting()` - 10 edges
7. `suggested()` - 10 edges
8. `_prepare_video()` - 9 edges
9. `_advance_from_failed()` - 8 edges
10. `_autodj_pick()` - 8 edges

## Surprising Connections (you probably didn't know these)
- `admin_change_password()` --calls--> `get_db()`  [EXTRACTED]
  app.py → app.py  _Bridges community 1 → community 3_
- `_prepare_video()` --calls--> `_apply_loudness()`  [EXTRACTED]
  app.py → app.py  _Bridges community 10 → community 6_
- `handle_connect()` --calls--> `get_db()`  [EXTRACTED]
  app.py → app.py  _Bridges community 11 → community 3_
- `direct_video()` --calls--> `_prepare_video()`  [EXTRACTED]
  app.py → app.py  _Bridges community 12 → community 6_
- `direct_video()` --references--> `login_required`  [EXTRACTED]
  app.py →   _Bridges community 12 → community 3_

## Import Cycles
- None detected.

## Communities (33 total, 20 thin omitted)

### Community 1 - "Admin Authentication and Security"
Cohesion: 0.10
Nodes (11): admin_change_password(), ban_check(), _ban_state(), check_password_hash(), forgot_password(), generate_password_hash(), init_db(), load_user() (+3 more)

### Community 2 - "Track Playback and Auto-DJ"
Cohesion: 0.10
Nodes (19): admin_settings_crossfade(), admin_settings_loudness(), advance(), _advance_from_failed(), _auto_start(), _autodj_pick(), _enrich_now(), fail_current() (+11 more)

### Community 3 - "Admin Settings and Loved Songs"
Cohesion: 0.08
Nodes (33): add_from_loved(), admin(), admin_history(), admin_love(), admin_settings(), admin_settings_chat(), admin_settings_consecutive(), admin_settings_leaderboard() (+25 more)

### Community 4 - "Cloud-DJ README Documentation"
Cohesion: 0.20
Nodes (9): Cloud-DJ, Features, Install, Linux / Raspberry Pi, Login, Mac, Tech, Windows (installer script) (+1 more)

### Community 5 - "YouTube URL and Title Fetching"
Cohesion: 0.40
Nodes (4): add(), clean_yt_url(), fetch_title(), run_ytdl()

### Community 6 - "Video Cache and Muxing"
Cohesion: 0.22
Nodes (6): _cached_video_path(), muxed_video(), _prepare_video(), _prune_video_cache(), _video_lock(), _ytdlp_base()

### Community 7 - "Windows Installer Script"
Cohesion: 0.42
Nodes (8): Install-Direct(), Install-WithWinget(), Refresh-Path(), Test-RealCommand(), Test-ValidPe(), Write-Info(), Write-Ok(), Write-Warn()

### Community 8 - "Server System Stats"
Cohesion: 0.29
Nodes (4): admin_system(), _lan_ip(), _read_proc(), _system_stats()

### Community 9 - "Install Script Logging"
Cohesion: 0.60
Nodes (5): err(), info(), ok(), install.sh script, warn()

### Community 10 - "Audio Loudness Normalization"
Cohesion: 0.40
Nodes (3): _apply_loudness(), _loudness_sidecar(), _measure_loudness()

### Community 11 - "Chat and Reaction Handling"
Cohesion: 0.40
Nodes (3): handle_connect(), handle_react_message(), handle_send_message()

### Community 15 - "Windows Build Workflow"
Cohesion: 0.09
Nodes (21): runs-on, steps, jobs, build, name, on, push, workflow_dispatch (+13 more)

### Community 23 - "Song Suggestions and Genre Lookup"
Cohesion: 0.16
Nodes (9): _album_genre(), _deezer_json(), _ensure_genre(), work(), _lookup_genre(), _parse_artist_title(), suggested(), genre_pool() (+1 more)

## Knowledge Gaps
- **20 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `get_db()` connect `Admin Settings and Loved Songs` to `Flask App Core Setup`, `Admin Authentication and Security`, `Track Playback and Auto-DJ`, `YouTube URL and Title Fetching`, `Chat and Reaction Handling`, `Queue Audio Streaming`, `Song Suggestions and Genre Lookup`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._
- **Should `Flask App Core Setup` be split into smaller, more focused modules?**
  _Cohesion score 0.1 - nodes in this community are weakly interconnected._
- **Why does `suggested()` connect `Song Suggestions and Genre Lookup` to `Flask App Core Setup`, `Track Playback and Auto-DJ`, `Admin Settings and Loved Songs`?**
  _High betweenness centrality (0.022) - this node is a cross-community bridge._
- **Should `Admin Authentication and Security` be split into smaller, more focused modules?**
  _Cohesion score 0.1 - nodes in this community are weakly interconnected._
- **Why does `proxy_seg()` connect `HLS Segment Proxy` to `Flask App Core Setup`, `Admin Settings and Loved Songs`?**
  _High betweenness centrality (0.011) - this node is a cross-community bridge._
- **Should `Track Playback and Auto-DJ` be split into smaller, more focused modules?**
  _Cohesion score 0.09848484848484848 - nodes in this community are weakly interconnected._
- **Should `Admin Settings and Loved Songs` be split into smaller, more focused modules?**
  _Cohesion score 0.07918367346938776 - nodes in this community are weakly interconnected._