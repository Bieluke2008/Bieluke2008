---
title: "PT1B. Introducció als instruments de l'aula. Oscil·loscopi analògic"
subtitle: "Ajustament inicial de l'oscil·loscopi analògic. Curs 2026-2027"
author: "Alumne/a: ______________________   Grup: ______   Data: ____________"
lang: ca
---

# Nota prèvia: realització amb simulador

Per la meva inassistència els dies en què es va fer aquesta pràctica al taller, no la vaig poder fer amb els aparells reals de l'aula. Per recuperar-la l'he feta amb un **simulador de laboratori** (fitxer `simulador.html`, s'obre amb qualsevol navegador). Hi surten dibuixats els mateixos models que hi ha al taller, amb el mateix aspecte, els mateixos comandaments i les mateixes característiques:

- **Oscil·loscopi analògic Hameg HM400 (40 MHz, 2 canals).** Té els comandaments VOLTS/DIV d'1 mV/div a 20 V/div i el TIME/DIV de 0,2 s/div a 100 ns/div. El valor triat s'indica amb un LED groc a l'anell de cada comandament. També té l'acoblament DC/AC i GND, POSITION 1 i 2, X-POSITION, el bloc de TRIGGER, AUTO/NORM, SLOPE, TRIGGER LEVEL i X-MAG ×10. Les entrades CH1 i CH2 són d'1 MΩ ∥ 15 pF i té la sortida de senyal de prova **PROBE ADJUST** (1 kHz / 1 MHz, uns 0,2 Vpp).
- **Generador de funcions Promax GF-232B (3 MHz)**, per a la Part C.
- Una **sonda ×1/×10** amb el trimmer de compensació, i un **cable BNC-cocodril**.

A cada captura es veu la posició dels comandaments: els LEDs de VOLTS/DIV i TIME/DIV i els botons il·luminats. A la franja inferior hi he afegit un resum dels valors de **VOLT/DIV** i **TIME/DIV**, com demana l'enunciat.

# 1. Posada en funcionament de l'oscil·loscopi

## Posar a terra

L'oscil·loscopi s'ha d'endollar amb un cable de tres conductors per tenir el xassís connectat a terra. És obligatori per seguretat: si un punt d'alta tensió toca la carcassa, el corrent se'n va per la presa de terra i no passa per la persona. A més, les masses dels dos canals estan unides per dins i també estan connectades a terra. Per això la pinça de massa de la sonda **sempre** s'ha de connectar a la massa del circuit. Si es connecta a un altre punt, es curtcircuita aquella part del circuit a través de la terra.

## Ajust inicial

Al Hameg HM400 he seguit aquests passos:

1. He engegat l'oscil·loscopi amb el botó vermell **POWER**.
2. **Intensitat i focus:** amb el botó **SELECT** he triat INTENS i FOCUS (s'encén el LED corresponent) i els he ajustat amb els botons **ADJUST − / +**. He deixat una intensitat baixa però suficient per veure bé el traç, i el focus al punt en què el traç es veu més nítid.
3. **Referència:** he posat l'acoblament d'entrada del CH1 en **GND** i amb **POSITION 1** he portat el traç a la línia central de la pantalla. Aquesta línia és la referència de 0 V.

![Ajust inicial: CH1 en GND i traç centrat amb POSITION 1](captures/01_ajust_inicial_GND.png){width=16.5cm}

**Resultat:** oscil·loscopi calibrat.

## Ajustament dels controls

1. He activat el canal I amb el botó **CH1**, i també he triat **CH1** com a font de disparament al bloc TRIGGER.
2. He posat el **VOLTS/DIV** i el **TIME/DIV** en una posició adequada per al senyal que s'ha de mesurar. El valor es llegeix al LED groc de cada anell.
3. He deixat el comandament variable **VAR** en posició calibrada, és a dir, desactivat.
4. He desactivat el multiplicador horitzontal **X-MAG ×10**, que queda apagat. L'HM400 no té multiplicador vertical.
5. He posat l'acoblament del canal I en **DC**, amb el botó AC apagat.
6. He posat el disparament en mode **automàtic**, amb el botó NORM apagat i per tant en mode AUTO.
7. Com que el senyal ja era estable (el LED **TRIG'd** encès), no ha calgat canviar el tipus de disparament. Si no ho fos, es podria ajustar amb TRIGGER LEVEL, SLOPE o el tipus d'acoblament del trigger (AC/DC/LF/TV).

# 2. Compensació d'una sonda / Senyal de prova

## Part A. Amb sonda

He connectat la sonda a l'entrada **CH1**, he posat els comandaments en la seva posició estàndard i he enganxat la punta (el ganxo) a la sortida **PROBE ADJUST** de l'oscil·loscopi. La pinça de cocodril l'he connectat al borne de massa del costat. Amb la sonda a **×10**, el senyal de 0,2 Vpp arriba a l'oscil·loscopi com 20 mVpp. Per això he fet servir **5 mV/div**, i així ocupa 4 divisions.

Abans d'ajustar-la, la sonda no estava compensada i l'ona quadrada sortia deformada:

![Sonda subcompensada (figura a): flancs arrodonits. 5 mV/div, 0,2 ms/div, DC](captures/02_sonda_subcompensada.png){width=16.5cm}

![Sonda sobrecompensada (figura b): puntes als flancs. 5 mV/div, 0,2 ms/div, DC](captures/03_sonda_sobrecompensada.png){width=16.5cm}

**Apartat 7:** amb un tornavís he girat el **trimmer de compensació** de la sonda fins que l'ona quadrada ha quedat perfecta, amb els flancs verticals i la part de dalt i la de baix planes:

![Sonda ben compensada (figura c). 5 mV/div, 0,2 ms/div, DC](captures/04_sonda_compensada.png){width=16.5cm}

**Apartat 6. Acoblament DC i AC:** sí que hi ha diferència.

- En **DC** el senyal va de 0 V a +0,2 V, perquè el senyal de prova té una component contínua de 0,1 V.
- En **AC** el condensador de l'entrada treu aquesta component contínua i l'ona queda centrada respecte del 0 V, de −0,1 V a +0,1 V.

La forma i l'amplitud pic a pic no canvien.

![Senyal de prova amb acoblament AC. 5 mV/div, 0,2 ms/div](captures/05_sonda_AC.png){width=16.5cm}

**Apartat 8. Atenuador de la sonda:**

- **Què passa amb el senyal visualitzat quan s'actua sobre l'atenuador?** Quan passo la sonda de ×10 a ×1, el senyal es fa 10 vegades més gran a la pantalla. A 5 mV/div sortiria fora de la pantalla. Per veure'l igual que abans he hagut de posar **50 mV/div**.
- **Quant atenua?** En posició ×10 la sonda divideix la tensió per **10**, que equival a −20 dB. Per tant, la tensió real és la que es llegeix a la pantalla multiplicada per 10.

![Sonda a ×1: per veure la mateixa altura cal 50 mV/div](captures/06_sonda_x1.png){width=16.5cm}

**Apartat 9. Comprovació dels cables:** amb el senyal de prova he comprovat la sonda i el cable BNC-cocodril, i tots dos han donat el senyal correcte. Com que he fet la pràctica amb el simulador, no he pogut comprovar els cables reals de l'aula. Aquesta comprovació s'haurà de fer al taller.

## Part B. Mesura del senyal de prova (cable BNC-cocodril)

He repetit els apartats anteriors amb un cable BNC-cocodril en lloc de la sonda, sense la part de compensació. He connectat la pinça vermella al PROBE ADJUST i la negra a massa. Aquest cable no atenua (×1), així que he fet servir **50 mV/div** i **0,2 ms/div**.

![Senyal de prova amb cable BNC-cocodril, acoblament DC. VOLTS/DIV = 50 mV, TIME/DIV = 0,2 ms](captures/07_partB_DC.png){width=16.5cm}

![Senyal de prova amb cable BNC-cocodril, acoblament AC. VOLTS/DIV = 50 mV, TIME/DIV = 0,2 ms](captures/08_partB_AC.png){width=16.5cm}

**Justificació de les característiques del senyal de prova:**

| Magnitud | Lectura a la pantalla | Valor |
|---|---|---|
| Tipus | Ona quadrada | Quadrada |
| Amplitud (Vpp) | 4 div × 50 mV/div | **0,2 Vpp** |
| Nivells en DC | de 0 div a +4 div respecte de la referència | **0 V i +0,2 V** |
| Període (T) | 5 div × 0,2 ms/div | **1 ms** |
| Freqüència | f = 1/T | **1 kHz** |

Aquests valors coincideixen amb els que hi ha imprès al tauler de l'HM400: «PROBE ADJUST 1 kHz / 1 MHz ca. 0.2 Vpp».

## Part C. Mesura de senyals del generador de funcions (opcional)

He connectat la sortida MAIN 50 Ω del Promax GF-232B al CH1 de l'HM400 i he mesurat tres senyals diferents:

![Senyal 1: ona quadrada. VOLTS/DIV = 1 V, TIME/DIV = 1 ms](captures/09_partC_quadrada_200Hz.png){width=16.5cm}

![Senyal 2: ona triangular. VOLTS/DIV = 0,5 V, TIME/DIV = 50 µs](captures/10_partC_triangular_5kHz.png){width=16.5cm}

![Senyal 3: ona sinusoïdal. VOLTS/DIV = 0,1 V, TIME/DIV = 2 µs](captures/11_partC_sinus_100kHz.png){width=16.5cm}

| Senyal | VOLTS/DIV | Vpp (div × V/div) | TIME/DIV | T (div × T/div) | f = 1/T |
|---|---|---|---|---|---|
| 1. Quadrada | 1 V | 4 div × 1 V = **4 Vpp** (2 Vp) | 1 ms | 5 div × 1 ms = **5 ms** | **200 Hz** |
| 2. Triangular | 0,5 V | 4 div × 0,5 V = **2 Vpp** (1 Vp) | 50 µs | 4 div × 50 µs = **200 µs** | **5 kHz** |
| 3. Sinusoïdal | 0,1 V | 6 div × 0,1 V = **0,6 Vpp** (0,3 Vp) | 2 µs | 5 div × 2 µs = **10 µs** | **100 kHz** |

Les freqüències mesurades coincideixen amb la que mostra la pantalla del generador (200 Hz, 5 kHz i 100 kHz).

# Qüestionari final

**1. Quins senyals de prova té l'oscil·loscopi de l'aula? Indiqueu l'amplitud i la freqüència.**
L'HM400 té la sortida **PROBE ADJUST**, que dona una **ona quadrada d'uns 0,2 Vpp** (de 0 V a 0,2 V) a **1 kHz**. També es pot seleccionar a **1 MHz**, que serveix per ajustar les sondes a alta freqüència. També té el **COMP. TESTER** (±10 Vpp, ~50 Hz), però aquest serveix per provar components, no és un senyal de calibratge.

**2. Per a què creus que serveix l'atenuador d'entrada d'una sonda?**
Serveix per **mesurar tensions més grans** que les que admet directament l'oscil·loscopi, perquè les divideix per 10. A més, amb ×10 la sonda té una **impedància d'entrada més alta** (uns 10 MΩ) i una capacitat més petita. Així carrega menys el circuit que es mesura, el modifica menys i permet mesurar senyals de més freqüència.

**3. Si hi ha diferències entre el senyal visualitzat en DC i en AC, quin és el senyal real que hi ha a l'entrada?**
El senyal real és el que es veu en **DC**. En AC, el condensador de l'entrada elimina la component contínua, de manera que el que es veu només és la part alterna del senyal.

**4. Quan creus que és útil l'acoblament d'entrada en DC?**
Quan es vol veure **el senyal complet**, és a dir, la component contínua (l'offset) més l'alterna. Per exemple, per mesurar tensions contínues o nivells lògics, per saber entre quines tensions es mou un senyal, o amb senyals de molt baixa freqüència, que l'acoblament AC deformaria.

**5. Terminal positiu i negatiu de la sonda i del cable:**

- **Sonda:** el terminal **a** (la punta o ganxo) és el **positiu** i va al punt de mesura. El terminal **b** (la pinça de cocodril del cable curt) és el **negatiu** i va a massa.
- **Cable BNC-banana:** el terminal **a**, la banana **vermella**, és el **positiu** i va al punt de mesura. El terminal **b**, la banana **negra**, és el **negatiu** i va a massa.

**6. Funcions dels comandaments assenyalats de l'oscil·loscopi (Hameg HM400):**

1. **VOLTS/DIV:** fixa la sensibilitat vertical de cada canal, és a dir, quants volts val cada divisió vertical de la pantalla (d'1 mV a 20 V). El LED groc indica el valor triat.
2. **Entrades CH1 i CH2 (canals d'entrada):** connectors BNC on es connecten la sonda o el cable de cada canal. Tenen una impedància d'1 MΩ ∥ 15 pF i admeten un màxim de 400 Vp.
3. **TIME/DIV:** fixa la base de temps, és a dir, quant temps val cada divisió horitzontal (de 0,2 s a 100 ns). Té el **VAR** per a un ajust variable, no calibrat.
5. **AUTO/NORM, SLOPE i TRIGGER LEVEL:** controlen el disparament. **AUTO/NORM** tria si el traç es veu sempre (AUTO) o només quan hi ha disparament (NORM). **SLOPE** tria si es dispara amb el flanc de pujada o de baixada. **TRIGGER LEVEL** fixa el nivell de tensió en què es dispara, i així s'aconsegueix una imatge estable.
6. **POSITION 1, POSITION 2 i X-POSITION:** desplacen el traç. POSITION 1 i 2 mouen verticalment el traç del canal 1 i del canal 2, i serveixen per fixar la referència de 0 V. X-POSITION el mou horitzontalment.
7. **DC/AC i GND:** acoblament d'entrada. **DC** mostra tot el senyal. **AC** elimina la component contínua. **GND** desconnecta el senyal i mostra la línia de referència de 0 V.

# Conclusions

- Abans de mesurar s'ha de fer sempre l'ajust inicial de l'oscil·loscopi: traç centrat en GND, VAR calibrat, X-MAG desactivat, acoblament DC i disparament en AUTO.
- Una sonda s'ha de compensar amb el senyal de prova de l'oscil·loscopi abans de fer-la servir. Si no, les ones quadrades es deformen (flancs arrodonits o amb puntes) i les mesures no són fiables.
- Si es treballa amb una sonda ×10, cal multiplicar per 10 la lectura de la pantalla.
- El senyal de prova de l'HM400 és una ona quadrada de 0,2 Vpp i 1 kHz, i ho he comprovat amb VOLTS/DIV i TIME/DIV.
