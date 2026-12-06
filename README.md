# Seat Logic Bioskop — Pixel Arcade (Hybrid Streamlit + React)

Versi Streamlit dengan **tampilan 100% identik versi React** (*React Custom Component* siap pakai) yang dipadukan dengan backend logika Python (`game/`).

## Kelebihan Versi Hybrid Ini
- **Tinggal Copy-Paste & Jalankan**: Bundle React sudah dibuild ke dalam `frontend_dist/` sehingga kamu **tidak perlu install Node.js** di komputermu.
- **Tampilan & UX 100% Sama dengan React**: Title Screen animasi marquee, pixel SVG sprite di kursi & HUD, suara 8-bit Web Audio, shortcut keyboard (`X/Y`, `R`, `T`, `M`, `Esc`), Light/Dark Mode, dan modal Victory/Jeda/Panduan berjalan instan di browser tanpa kedip.
- **Backend Logika Python**: Soal tetap (`game/puzzles.py`), generator soal acak (`game/random_puzzles.py`), rule engine (`game/rules.py`), dan ke-5 algoritma AI Solver (**DFS, BFS, Dijkstra, Greedy, A\*** di `game/solver.py`) tetap diproses oleh Python dan dikirim ke UI.

## Menjalankan Secara Lokal

Salin seluruh isi folder `streamlit_app/` ke folder proyekmu, lalu jalankan:

```bash
python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run main.py
```

Atau di Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run main.py
```

Buka `http://localhost:8501` di browser.
