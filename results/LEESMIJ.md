# Adaptief verdelen met de device-profiler

Het oorspronkelijke prototype staat in [commit e4cc722](https://github.com/hydra-mesh/device-profiler/commit/e4cc722a24fe17f933b9f168d3f0cfff53259ab2).
De module is een prototype in de ontwikkelmap. Er is geen publieke export toegevoegd.

- Open scheduler.html in een browser om alle liveproeven te bekijken.
- Voer `python3 vergelijk.py` uit in deze map om resultaten.txt opnieuw te berekenen.
- De mappen eerste en tweede bevatten de originele livegegevens en aparte samenvattingen.
- prediction.json en scheduler-replay.json horen bij de simulatie, die losstaat van de liveproef.
- [SCHEDULER.md](../scripts/SCHEDULER.md) beschrijft de implementatie, de eerste proef en de simulatie.

## Resultaten lezen

P verdeelt naar rato van de gemeten JavaScript-score, A leert na elke ronde en E verdeelt gelijk.
Iedere vergelijking bevat per strategie acht rondes met dezelfde taken. De drie strategieën
draaiden in afzonderlijke tijdvensters met een afwisselende volgorde. Binnen elke strategie
werkten drie browsers tegelijkertijd. Tijdwinst is 100 × (1 − A/P) voor de opgetelde tijden.
De kolom med.% is de mediaan van de procentuele tijdwinsten per vergelijking.
MaxA/P geeft de grootste verhouding tussen de adaptieve tijd en de vaste profieltijd.
Wachttijd is de tijd tussen een individuele respons en de laatste respons van een ronde,
gedeeld door de totale beschikbare tijd van de drie workers, opgeteld over alle rondes.

De drie browsers deelden één Linux-VM. De eerste proef gebruikte logische CPU's 0,1,2
voor Chromium, Firefox en WebKit. De tweede gebruikte 1,2,0. In proef twee kreeg de
concurrerende worker ook een noodstop na 90 seconden. Alle proeven waren ruim eerder klaar.
In beide proeven stopte de concurrent aan het einde van elke strategie met extra belasting.

Voor de gevoeligheidsanalyse trekken we per taak en proef zes blokken met teruglegging.
De twee belastingscondities van één blok blijven bij elkaar. De middelste 95% van 5.000
herberekeningen gaf 16,2% tot 31,7% tijdwinst. Die spreiding beschrijft de gemeten blokken.
Ze doet geen uitspraak over andere machines, netwerken of productietaken.

De grootste vertraging staat in proef twee, SHA-256, extra belasting, blok 2.
In de eerste ronde met identieke verdeling kostten 51 eenheden in Chromium 284 ms
bij de adaptieve proef en 94 ms bij de vaste. De scheduler gaf Chromium daarna 13
eenheden en WebKit 64. De tijdvensters verschilden dus al vóór de eerste bijsturing.
