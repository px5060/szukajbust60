# SZUKAJ BUST — modele wersji A (BUST od razu po BUST-cie)

Appka = `../index.html` (repo osobne od RAZEM i SZUKAJ, własny adres). Szablon i narzędzia jak w `szukaj60`.

- **Silnik** = ten sam FSM co SZUKAJ (1:1 z silnikiem 1T z RAZEM): STEP (SERIA ×x albo UKŁAD) → TRIGGER → zakład na TRIGGER+offset,
  progresja trwała K8 (8, 8, 16, 32, 64, 128, 256, 512), kurs 3,0. `engine.py`: `sim` (bez zmian) i `simA` (ten sam przebieg plus
  odstępy między BUST-ami w cyklach, powtórki i okres sprawdzenia). `xcheck.py`: silnik JS ze strony = engine.py (sim i simA).
- **Powtórka** = BUST, po którym następny cykl też skończył się BUST-em (odstęp 1 cykl; `GAP = 2` w search.py,
  `gap` w konfiguracji strony — przygotowane na późniejsze rozszerzenie o kolejne cykle).
- **Nauka / sprawdzenie**: cykle zakończone na pierwszych 65% kodów / na ostatnich 35% (`SPLIT = 0.65`).
- **Kryteria** (domyślne): progi cykle/BUST jak w SZUKAJ, min. 100 cykli (przedziały 100–200 · 201–300 · 301–400 · 401+, w każdym „od X” i „max Y” BUST), min. 1 BUST (od 12.2026), max 0 powtórek.
- **GRA**: modele w kryteriach tuż po BUST-cie (ostatni zakończony cykl = BUST).

## Pula z chmury

```
pip install numba numpy
python3 search.py t60 x1x ; python3 search.py t60 xx1
python3 build_szukaj.py t60          # → ../index.html
```

`search.py` liczy kilka milionów konfiguracji na bazie `seed_t60.txt` (+ `dopisane.txt`, jeśli jest), zapisuje pulę
(od 100 cykli, od 2 BUST-ów, max 2 powtórki, progi BUST +1; najlepsze wg powtórek, potem BUST/cykl, w przedziałach cykli)
i uczciwy test: modele wybrane tylko na nauce, wynik na sprawdzeniu (pole `test` w puli, widoczne w appce).
`--dolacz` dokłada modele z innym ziarnem: `python3 search.py t60 x1x 6000000 21 --dolacz`.

**Odświeżanie co 100 nowych kodów (stałe numery P):** `dopisane.txt` = kody z telefonu po bazie (`all50/analiza/narzedzia/pule.py --przygotuj`), potem `python3 search.py t60 x1x 6000000 7 --stale` i `build_szukaj.py t60`. `--stale`: stara pula zostaje na początku w tej samej kolejności, nowe modele na końcu — P… w MOJE i w analizie się nie zmieniają. `build_szukaj.py` dopuszcza pulę liczoną do końca `dopisane.txt`; baza `seed_*.txt` zostaje = MASTER_SEED RAZEM (kody z telefonu są zapisane względem niej). Potem `przytnij.py` (all50): modele poza domyślnymi kryteriami wypadają, numery zostają (lista `nr` w puli; search.py ją przenosi i zapisuje `przed`), modele z MOJE — tylko po pytaniu. W puli jest `zmiana` (dodano / usunięto względem puli sprzed odświeżenia): appka raz na urządzeniu pokazuje pasek „📦 Nowa pula modeli … dodano …, usunięto …” (stuknięcie zamyka), a w ustawieniach „ostatnia zmiana puli”.

**Odświeżenie 12.2026 (limity 1/3/5/7, min 1 LOST, 0 powtórek):** `python3 pelne.py . t50 x1x kand.json` (wszystkie kombinacje) → `python3 pula.py . t50 x1x kand.json` (stare numery P zostają, nowe na końcu) → `przytnij.py --zapisz` → `build_szukaj.py`.
