# Minimum Spanning Tree Blitz — entry

Kruskal yang dioptimasi untuk kecepatan, Python 3.13 stdlib saja.

- Baca graf dari satu-satunya file di mount input (`MAKEFUN_INPUT_DIR`,
  `/input` di container grader), tulis jawaban ke mount output.
- Parsing: `read().split()` + `map(int, ...)` sekali jalan; edge dibangun
  sebagai tuple `(w, u, v)` agar `list.sort()` mengurutkan berdasarkan bobot.
  Loop (`u == v`) dibuang saat membangun list agar sort lebih kecil.
- Union-find iteratif dengan path halving (inline, tanpa pemanggilan
  fungsi per edge) + union by size; berhenti segera setelah `n-1` edge
  diambil. Integer eksak Python — tidak ada float, tidak ada pemotongan
  32/53 bit, jawaban boleh melewati 2^63.
- Graf 1 vertex dijawab 0; graf tak terhubung dijawab -1.

Hasil terukur (mesin ini): practice test (17.600 vertex / 50.600 edge)
~0,14 dtk; graf acak ukuran maksimum (50.000 vertex / 100.000 edge)
~0,31 dtk. `grade-local --driver process`: 100/100, 7/7 contoh lolos.
