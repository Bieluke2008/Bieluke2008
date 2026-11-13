---
title: "PT1C. Mesura del senyal proporcionat pel generador de funcions. Senyals senoidals"
subtitle: "Introducció als instruments de l'aula"
author: "Alumne/a: ______________________   Grup: ______   Data: ____________"
lang: ca
---

# Nota prèvia: realització amb simulador

Per la meva inassistència els dies en què es va fer aquesta pràctica al taller, no la vaig poder fer amb els aparells reals de l'aula. Per recuperar-la l'he feta amb un **simulador de laboratori** (fitxer `simulador.html`, s'obre amb qualsevol navegador). Hi surten dibuixats els mateixos models que hi ha al taller, amb el mateix aspecte, els mateixos comandaments i les mateixes característiques:

- **Generador de funcions Promax GF-232B (3 MHz).** Té una pantalla LED verda que només mostra la freqüència, amb els indicadors M/k/Hz i de forma d'ona. També té un teclat amb les tecles WAVE, 0–9, el punt, ◀ ▶, SHIFT i OUTPUT ON. Els comandaments giratoris són FREQUENCY, DUTY, OFFSET i AMPL. L'offset s'activa estirant el comandament (ADJ) i va de −5 V a +5 V sobre 50 Ω (±10 V en circuit obert). L'amplitud arriba a 10 Vpp sobre 50 Ω, i estirant el comandament (−40 dB) s'atenua el senyal. Té les sortides TTL i MAIN de 50 Ω.
- **Oscil·loscopi analògic Hameg HM400 (40 MHz, 2 canals).** Té una pantalla de 10 × 8 divisions amb les línies del 0 %, 10 %, 90 % i 100 %, i els botons CH1, CH2, DUAL, ADD, XY i COMP. Els comandaments VOLTS/DIV van d'1 mV/div a 20 V/div i el TIME/DIV va de 0,2 s/div a 100 ns/div. El valor triat s'indica amb un **LED groc** a l'anell de cada comandament. També té l'acoblament DC/AC i GND per a cada canal, INV, POSITION 1 i 2, el bloc de TRIGGER (CH1/CH2/LINE/EXT i AC/DC/LF/TV), TRIGGER LEVEL, X-MAG ×10, i les entrades CH1 i CH2 (1 MΩ ∥ 15 pF).

Com que el GF-232B no mostra l'amplitud ni l'offset, aquests valors s'han d'ajustar i comprovar amb l'oscil·loscopi, igual que al taller. Com demana la nota de la pràctica, a cada captura es veu la posició dels comandaments (els LEDs de V/DIV i T/DIV de l'HM400). A la franja inferior hi he afegit un resum dels paràmetres del generador i dels valors de **V/DIV** i **T/DIV**.

Els valors de les taules són els que he llegit a la pantalla de l'oscil·loscopi comptant divisions (valor = nombre de divisions × escala). Les magnituds que no es poden mesurar directament amb l'oscil·loscopi (Vef i f) les he calculat.

# I part

## a) Senyal sinusoïdal d'1 kHz i 1 Vp

Al GF-232B he triat l'ona sinusoïdal amb la tecla WAVE i he entrat la freqüència pel teclat (1, kHz). La pantalla mostra «1.0000 kHz». Amb OUTPUT ON he activat la sortida MAIN 50 Ω. Amb l'oscil·loscopi he ajustat l'amplitud fins a tenir 1 Vp. Amb **V/DIV = 0,5 V** i **T/DIV = 0,2 ms** el senyal ocupa 4 divisions de pic a pic i un període ocupa 5 divisions. Per tant, T = 5 × 0,2 ms = 1 ms i la freqüència és exactament 1 kHz, de manera que no cal reajustar el generador.

![Senyal d'1 kHz i 1 Vp, acoblament CC. V/DIV = 0,5 V, T/DIV = 0,2 ms](captures/01_a_1kHz_DC.png){width=16.5cm}

### Variació dels comandaments VOLTS/DIV i TIME/DIV

Si les escales no són les adequades, la mesura es complica:

![V/DIV = 100 mV (massa petit): els pics surten de la pantalla.](captures/02_a_vdiv_100mV.png){width=16.5cm}

![V/DIV = 5 V (massa gran): el senyal es fa molt petit i no es pot llegir amb precisió.](captures/03_a_vdiv_5V.png){width=16.5cm}

![T/DIV = 2 ms (massa gran): surten 20 períodes comprimits.](captures/04_a_tdiv_2ms.png){width=16.5cm}

![T/DIV = 20 µs (massa petit): només es veu una part d'un període.](captures/05_a_tdiv_20us.png){width=16.5cm}

### Acoblament AC

![Mateix senyal amb acoblament CA. V/DIV = 0,5 V, T/DIV = 0,2 ms](captures/06_a_1kHz_AC.png){width=16.5cm}

**Justificació:** el generador dona una ona sinusoïdal pura, sense cap component de contínua (CC). Per això, quan passo de l'acoblament CC al CA el senyal no canvia.

### Taula de mesures (paràmetres òptims: V/DIV = 0,5 V, T/DIV = 0,2 ms)

| Magnitud | Valor mesurat/calculat |
|---|---|
| Vp | 2 div × 0,5 V = **1 V** |
| Vpp | 4 div × 0,5 V = **2 V** |
| VDC | **0 V** (el senyal és simètric respecte de la referència) |
| Vef | Vp/√2 = 1/√2 = **0,707 V** (calculat) |
| T | 5 div × 0,2 ms = **1 ms** |
| f | 1/T = **1 kHz** (calculat) |

### Repetició amb un offset d'1 V

Al generador he estirat el comandament OFFSET (posició ADJ) i l'he girat fins a tenir una tensió d'offset d'1 V. Amb acoblament CC tot el senyal puja 1 V. Per veure'l sencer amb 0,5 V/div he baixat la referència de terra 2 divisions amb el comandament POSITION 1.

![Offset 1 V, acoblament CC. V/DIV = 0,5 V, T/DIV = 0,2 ms, referència a −2 div](captures/07_a_offset_DC.png){width=16.5cm}

![Offset 1 V, acoblament CA. V/DIV = 0,5 V, T/DIV = 0,2 ms](captures/08_a_offset_AC.png){width=16.5cm}

**Justificació:** ara el senyal sí que té component de contínua. Amb acoblament **CC** es veu desplaçat cap amunt (va de 0 V a 2 V). Amb acoblament **CA** el condensador de l'entrada de l'oscil·loscopi bloqueja la contínua i el senyal torna a quedar centrat a 0 V. Per tant, amb CA es pot mesurar la part alterna però no l'offset.

| Magnitud | Valor mesurat/calculat |
|---|---|
| Vp | 2 div × 0,5 V = **1 V** (component alterna) |
| Vpp | 4 div × 0,5 V = **2 V** (Vmàx = 2 V, Vmín = 0 V) |
| VDC | 2 div × 0,5 V = **1 V** (centre del senyal respecte de la referència, en CC) |
| Vef | Part alterna: 0,707 V. Total: √(1² + 0,707²) = **1,225 V** (calculat) |
| T | 5 div × 0,2 ms = **1 ms** |
| f | **1 kHz** (calculat) |

# II part

## b) Senyal de 0,1 Vpp, f = 250 kHz i 0,5 V d'offset

Per obtenir una amplitud tan petita he estirat el comandament AMPL (atenuador de −40 dB). Aquest senyal té una part alterna molt petita sobre una contínua molt més gran, així que he fet dues mesures:

1. Amb acoblament **CC** a 0,1 V/div i la referència baixada 3 divisions, per mesurar la component contínua.
2. Amb acoblament **CA** a 20 mV/div, per mesurar amb precisió la part alterna, que ara ocupa 5 divisions.

![Apartat b) acoblament CC. V/DIV = 0,1 V, T/DIV = 1 µs, referència a −3 div](captures/09_b_250kHz_DC.png){width=16.5cm}

![Apartat b) acoblament CA. V/DIV = 20 mV, T/DIV = 1 µs](captures/10_b_250kHz_AC.png){width=16.5cm}

| Magnitud | Valor mesurat/calculat |
|---|---|
| Vp | 2,5 div × 20 mV = **50 mV** (CA) |
| Vpp | 5 div × 20 mV = **0,1 V** (CA) |
| VDC | 5 div × 0,1 V = **0,5 V** (CC, des de la referència fins al centre del senyal) |
| Vef | Part alterna: 0,05/√2 = 35,4 mV. Total: √(0,5² + 0,0354²) ≈ **0,501 V** (calculat) |
| T | 4 div × 1 µs = **4 µs** |
| f | 1/4 µs = **250 kHz** (calculat) |

## c) Senyal de 0,5 Vp i f = 50 kHz (sense offset)

![Apartat c) acoblament CC. V/DIV = 0,2 V, T/DIV = 5 µs](captures/11_c_50kHz_DC.png){width=16.5cm}

![Apartat c) acoblament CA. V/DIV = 0,2 V, T/DIV = 5 µs](captures/12_c_50kHz_AC.png){width=16.5cm}

Com que no hi ha offset, el senyal és igual amb acoblament CC i amb CA.

| Magnitud | Valor mesurat/calculat |
|---|---|
| Vp | 2,5 div × 0,2 V = **0,5 V** |
| Vpp | 5 div × 0,2 V = **1 V** |
| VDC | **0 V** |
| Vef | 0,5/√2 = **0,354 V** (calculat) |
| T | 4 div × 5 µs = **20 µs** |
| f | 1/20 µs = **50 kHz** (calculat) |

# Aplicació pràctica. Resposta en freqüència d'un filtre

**Filtres passius.** El filtre de la figura es fa servir en els filtres de creuament per eliminar les freqüències no desitjades que arriben a un altaveu. Al simulador l'he muntat en una protoboard entre el generador i l'oscil·loscopi. L'HM400 està en mode **DUAL**. El canal **CH1** mesura l'entrada **Vi** (traç groc-verd) i el canal **CH2** mesura la sortida **Vo** (traç blavós).

## a) Valors de resistència i condensador

- **R = 1 kΩ** (marró, negre, vermell, or)
- **C = 100 nF** (codi 104)

Freqüència de tall: fc = 1/(2·π·R·C) = 1/(2·π·1000·100·10⁻⁹) ≈ **1.592 Hz**

## b) Muntatge i senyals

He aplicat a l'entrada un senyal sinusoïdal de **1 Vpp** (0,5 Vp). A cada freqüència he retocat l'amplitud del generador perquè Vi es mantingués a 1 Vpp.

![Filtre a 250 Hz. CH1 = Vi, CH2 = Vo, 0,2 V/div, T/DIV = 1 ms](captures/13_filtre_250Hz.png){width=16.5cm}

![Filtre a 2 kHz (prop de fc). CH1 i CH2 a 0,2 V/div, T/DIV = 0,1 ms](captures/14_filtre_2kHz.png){width=16.5cm}

![Filtre a 16 kHz. CH1 a 0,2 V/div, CH2 a 20 mV/div, T/DIV = 10 µs](captures/15_filtre_16kHz.png){width=16.5cm}

## c) Taula de mesures

| f (Hz) | Vi (Vpp) | Vo (Vpp) | G = Vo/Vi | G (dB) = 20·log(Vo/Vi) |
|---:|---:|---:|---:|---:|
| 16 | 1 | 1,00 | 1,00 | 0,0 |
| 32 | 1 | 1,00 | 1,00 | 0,0 |
| 60 | 1 | 1,00 | 1,00 | 0,0 |
| 125 | 1 | 1,00 | 1,00 | 0,0 |
| 250 | 1 | 0,99 | 0,99 | −0,1 |
| 500 | 1 | 0,95 | 0,95 | −0,4 |
| 1.000 | 1 | 0,85 | 0,85 | −1,4 |
| 2.000 | 1 | 0,62 | 0,62 | −4,2 |
| 4.000 | 1 | 0,37 | 0,37 | −8,6 |
| 8.000 | 1 | 0,20 | 0,20 | −14,0 |
| 16.000 | 1 | 0,099 | 0,099 | −20,1 |
| 32.000 | 1 | 0,050 | 0,050 | −26,0 |
| 64.000 | 1 | 0,025 | 0,025 | −32,0 |

## d) Resposta en freqüència

![Resposta en freqüència del filtre (escala logarítmica de 10 Hz a 100 kHz)](captures/16_bode_filtre.png){width=15cm}

## e) Justificació del tipus de filtre

És un **filtre passa-baixos de primer ordre (RC)**:

- A freqüències baixes (fins a uns 250 Hz) el condensador té una reactància Xc = 1/(2πfC) molt més gran que R. Gairebé no hi passa corrent, Vo ≈ Vi i el guany és pràcticament 0 dB.
- A mesura que la freqüència puja, Xc disminueix i el condensador "curtcircuita" la sortida, de manera que Vo baixa.
- El guany cau **−3 dB a la freqüència de tall** fc ≈ 1,6 kHz. Per sobre de fc baixa uns **−20 dB per dècada** (de 16 kHz a 64 kHz, és a dir, en dues octaves, passa de −20 dB a −32 dB, uns −6 dB per octava).

En un filtre de creuament aquest filtre aniria a l'altaveu de **greus (woofer)**, perquè hi deixa passar les freqüències baixes i atenua les altes.

## f) Fase entre l'entrada i la sortida (opcional)

Repetint l'escombrada en mode DUAL es veu que **la fase sí que varia amb la freqüència**. La sortida va endarrerida respecte de l'entrada, i el desfasament és φ = −arctg(f/fc):

- A 250 Hz el desfasament és molt petit (≈ −9°) i els dos senyals gairebé coincideixen.
- A 2 kHz el retard es veu clarament (≈ −51°, uns 0,7 div a 0,1 ms/div).
- A 16 kHz s'acosta a −90° (≈ −84°): la sortida queda gairebé un quart de període endarrerida.

# Conclusions

- Per mesurar bé amb l'oscil·loscopi cal triar unes escales V/DIV i T/DIV amb què el senyal ocupi bona part de la pantalla sense sortir-ne i en què es vegin entre 1 i 3 períodes.
- L'acoblament CC mostra el senyal complet (alterna més contínua). L'acoblament CA elimina la component contínua i va bé per mesurar petites variacions sobre un offset gran, com a l'apartat b).
- La tensió eficaç i la freqüència no es llegeixen directament a la pantalla: es calculen a partir de Vp i de T.
- El filtre RC estudiat és un passa-baixos amb fc ≈ 1,6 kHz i una pendent de −20 dB/dècada, i introdueix un retard de fase que va de 0° a −90°.
