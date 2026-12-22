# Detyra 3 · Inteligjenca Artificiale
**Edison Ndou · FIEK · 24/12/2026**

## MiniMax dhe Alpha-Beta në fundlojën me mbretëresha

Në thellësinë 4, e bardha fiton mbretëreshën me **1. Qxd5**. Kur radha i takon së zezës, **1...Qxd4** fiton një ushtar. Në të tetë krahasimet, të dy algoritmet dhanë të njëjtën lëvizje, vlerë dhe linjë kryesore.

## Ekzekutimi

Nga dosja e projektit me Python 3.10 ose më të ri përdoren komandat e mëposhtme.

~~~shell
python -m pip install -r requirements.txt
python main.py
~~~

Programi shfaq tabelën, të dy FEN-et dhe matjet. Çdo ekzekutim përditëson skedarin rezultatet.csv. Tabelat më poshtë ruajnë matjet e ekzekutimit të fundit para dorëzimit në Windows me Python 3.12.14 dhe chess 1.11.2. Biblioteka administron rregullat dhe shënimin e lëvizjeve. Kërkimi dhe vlerësimi janë implementuar në kerkimi.py.

## Pozicioni

~~~
    a b c d e f g h
 8  . . . . . . . .  8
 7  . . . . . p k .  7
 6  . . . . . . p .  6
 5  . . . q . . . .  5
 4  . . . P . . . .  4
 3  . . . . . Q . .  3
 2  . . . . . P K .  2
 1  . . . . . . . .  1
    a b c d e f g h

8/5pk1/6p1/3q4/3P4/5Q2/5PK1/8 w - - 0 1
8/5pk1/6p1/3q4/3P4/5Q2/5PK1/8 b - - 0 1
~~~

Shkronjat e mëdha tregojnë të bardhat. Skenarët janë të pavarur dhe ndryshon vetëm radha. Një nivel i kërkimit përfaqëson një lëvizje të njërës palë.

## Metoda

E bardha maksimizon vlerën dhe e zeza e minimizon. MiniMax shqyrton çdo vazhdim ligjor deri te kufiri ose fundi i lojës. Alpha-Beta mban kufirin e poshtëm α për MAX dhe kufirin e sipërm β për MIN. Kur α ≥ β, vazhdimet e mbetura nuk mund ta përmirësojnë vendimin e paraardhësit. Të dyja mënyrat shqyrtojnë kapjet së pari dhe ruajnë lëvizjen e parë në rast barazimi.

Vlerësimi në centiushtarë (cp) është diferenca mes pikëve të së bardhës dhe së zezës. Për secilën palë mblidhen këto pikë.

- **Materiali** jep 100 për ushtar, 320 për kalë, 330 për oficer, 500 për torrë dhe 900 për mbretëreshë.
- **Pozicioni** jep 8 për çdo rresht që ushtari ka përparuar nga rreshti fillestar.
- **Siguria e mbretit** jep 12 për çdo ushtar të vetin pranë mbretit dhe 35 për kërcënimin me shah të mbretit kundërshtar.
- **Kontrolli i qendrës** jep 4 për secilën fushë të kontrolluar nga d4, e4, d5 dhe e5. Çdo fushë numërohet vetëm një herë për palë.

Mati vlen ±(100000 − numri i gjysmëlëvizjeve nga rrënja), me shenjë pozitive kur fiton e bardha. Pati dhe materiali i pamjaftueshëm vlejnë zero. Me numëruesin fillestar zero dhe vetëm katër nivele nuk arrihet as kufiri i 50 lëvizjeve, as përsëritja e trefishtë.

## Rezultatet eksperimentale

Çdo thirrje e kërkimit numërohet si nyje, përfshirë rrënjën dhe gjethet. Koha matet një herë për konfigurim me perf_counter_ns, pa afishimin dhe shkrimin në skedar. PV paraqitet në shënimin standard SAN. Shenja + pas lëvizjes tregon shah.

### E bardha në lëvizje

| Thellësia | Algoritmi | Nyjet | Koha (ms) | Lëvizja | cp | PV |
|---:|---|---:|---:|---|---:|---|
| 1 | MiniMax | 9 | 0.493900 | Qxd5 | 908 | 1. Qxd5 |
| 1 | Alpha-Beta | 9 | 0.273900 | Qxd5 | 908 | 1. Qxd5 |
| 2 | MiniMax | 214 | 5.885300 | Qxd5 | 896 | 1. Qxd5 f6 |
| 2 | Alpha-Beta | 25 | 0.878100 | Qxd5 | 896 | 1. Qxd5 f6 |
| 3 | MiniMax | 4547 | 114.680000 | Qxd5 | 931 | 1. Qxd5 f6 2. Qd7+ |
| 3 | Alpha-Beta | 275 | 7.304400 | Qxd5 | 931 | 1. Qxd5 f6 2. Qd7+ |
| 4 | MiniMax | 109986 | 2770.204700 | Qxd5 | 904 | 1. Qxd5 f5 2. Qe5+ Kh7 |
| 4 | Alpha-Beta | 830 | 26.582400 | Qxd5 | 904 | 1. Qxd5 f5 2. Qe5+ Kh7 |

### E zeza në lëvizje

| Thellësia | Algoritmi | Nyjet | Koha (ms) | Lëvizja | cp | PV |
|---:|---|---:|---:|---|---:|---|
| 1 | MiniMax | 29 | 0.817900 | Qxf3+ | -943 | 1...Qxf3+ |
| 1 | Alpha-Beta | 29 | 0.779800 | Qxf3+ | -943 | 1...Qxf3+ |
| 2 | MiniMax | 508 | 13.060800 | Qg5+ | 0 | 1...Qg5+ 2. Kf1 |
| 2 | Alpha-Beta | 90 | 3.038300 | Qg5+ | 0 | 1...Qg5+ 2. Kf1 |
| 3 | MiniMax | 12720 | 314.863800 | Qxd4 | -228 | 1...Qxd4 2. Kh3 Qxf2 |
| 3 | Alpha-Beta | 596 | 16.523900 | Qxd4 | -228 | 1...Qxd4 2. Kh3 Qxf2 |
| 4 | MiniMax | 289748 | 7448.118000 | Qxd4 | -116 | 1...Qxd4 2. Qg3 Qd5+ 3. f3 |
| 4 | Alpha-Beta | 2914 | 92.776700 | Qxd4 | -116 | 1...Qxd4 2. Qg3 Qd5+ 3. f3 |

## Krahasimi dhe përfundimi

Reduktimi i nyjeve llogaritet me 100 × (1 − nyjet AB / nyjet MiniMax). Përshpejtimi është koha MiniMax / koha AB.

| Thellësia | Nyje të kursyera, e bardha | Përshpejtimi | Nyje të kursyera, e zeza | Përshpejtimi |
|---:|---:|---:|---:|---:|
| 1 | 0.00% | 1.80× | 0.00% | 1.05× |
| 2 | 88.32% | 6.70× | 82.28% | 4.30× |
| 3 | 93.95% | 15.70× | 95.31% | 19.06× |
| 4 | 99.25% | 104.21× | 98.99% | 80.28× |

Në nivelin 1 të gjitha lëvizjet duhen vlerësuar. Dallimet nën një milisekondë në këtë nivel mund të vijnë nga luhatjet e matjes. Nga niveli 3 në 4, për të zezat MiniMax kaloi nga 12 720 në 289 748 nyje, ndërsa Alpha-Beta nga 596 në 2 914. Prerja uli ndjeshëm koston edhe pse të dy kërkimet u zgjeruan.

**Pse ndryshon zgjedhja e së zezës?** Në nivelin 1, kapja Qxf3+ duket fitimprurëse sepse kërkimi ndalet para përgjigjes Kxf3. Në nivelin 2 zgjidhet Qg5+ me vlerë zero. Në nivelin 3, pas Qxd4 dhe Kh3, e zeza merr edhe ushtarin f2. Në nivelin 4, e bardha zgjedh Qg3 dhe pas Qd5+ luan f3. Vlerësimi kalon nga −228 në −116 cp.

Për të bardhat, mbretëresha në f3 mbron mbretin g2 përgjatë diagonales d5–e4–f3–g2. Me Qxd5 ajo kap drejtpërdrejt figurën sulmuese. Kjo zgjedhje mbeti e njëjtë në çdo thellësi.

Optimaliteti vlen për funksionin e zgjedhur dhe horizontin e analizuar. Këto matje nuk provojnë rezultatin përfundimtar të lojës. Përfitimi në kohë varet edhe nga renditja e lëvizjeve dhe ngarkesa e kompjuterit.
