# Så arbetar vi

Gäller alla projekt, alla verktyg och alla maskiner. Det här är den enda filen
med gemensamma regler.

Målet är att nästa session, i vilket verktyg som helst, kan ta vid utan att
fråga. Allt nedan finns för det.

## Var saker står

- **Projekten:** [`PROJEKT.md`](PROJEKT.md). En rad per projekt, med länk till läget.
- **Läget för ett projekt står på ett enda ställe**, det som `PROJEKT.md` pekar på:
  - Projekt med privat kodrepo: i kodrepot (`handoff.md`, `decisions.md`, `lessons.md`).
  - Projekt med publikt kodrepo, eller utan repo: här, i `projekt/<namn>/`.
- **Lärdomar som gäller flera projekt:** [`LARDOMAR.md`](LARDOMAR.md).
- **Skills:** [`SKILLS.md`](SKILLS.md). **Idéer:** [`BACKLOGG.md`](BACKLOGG.md).
- **Beslut om själva arbetssättet:** [`BESLUT.md`](BESLUT.md).

Inget viktigt får bara finnas i en chatt eller i ett verktygs eget minne. Provet:
hade minnet raderats i natt, förlorade vi något?

## Ett pass

1. **Läs** projektets rad i `PROJEKT.md` och sedan lägesfilen. Resten läses när
   uppgiften kräver det. Kodrepots egna regler gäller också, och vinner i det repot.
2. **Se vad som pågår.** Hämta färskt, lista öppna PR:er och kontrollera vilken gren
   arbetskatalogen står på. En öppen PR är ett anspråk. Kan flera sessioner arbeta i
   samma repo: ta en egen worktree och öppna en utkast-PR direkt.
3. **Egen gren från färsk `main`.** Namnet beskriver arbetet, inte verktyget:
   `arbete/kort-beskrivning`.
4. **Arbeta i små steg och committa ofta.** Rör inte sådant uppgiften inte gäller.
5. **Kontrollera** (se Prov och granskning).
6. **Skriv läget i samma PR som arbetet.** Bor läget här blir det en egen PR här.
7. **Öppna PR:en.** Fråga inte om lov för det.

Tar kvoten slut: pusha det som finns och skriv var det slutade. Ett halvt pass som
säger det är användbart. Ett halvt pass som ser färdigt ut är dyrare än inget.

## Lägesfilen

Skrivs om, fylls inte på. Historiken finns i git. Högst 300 rader. Den svarar på:

- **Läget nu:** vad som är gjort, med datum och hur det kontrollerades.
- **Väntar på människan:** beslut, pengar, åtkomst, prov i verkligheten.
- **Nästa steg**, i ordning.
- **Fällor:** det som ser rätt ut men inte är det.

Beslut skrivs i beslutsloggen med vad, varför och vad som valdes bort. Ett beslut som
ersätter ett annat säger vilket, och det gamla markeras som ersatt. En lärdom är en
regel någon annan kan använda, med fallet som bevis.

## Sant före snyggt

- **Mät, gissa inte.** Går det inte att kontrollera: säg det, och skriv vad som skulle
  avgöra saken. Datera mätningar, för de åldras.
- **Utskriften är beviset.** Skriv vilket kommando som kördes och vad det svarade,
  eller att det inte kördes. Skilj på läst, kört och antaget.
- **Ett faktum har en plats.** Länka i stället för att kopiera. Hittar du två versioner,
  ta reda på vilken som stämmer och rätta den andra.

## Prov och granskning

- **Systemutveckling byggs test först.** Provet ska ses falla innan koden skrivs.
  Undantag: diagram, ritningar och annat utan körbar logik.
- **Ett prov får aldrig försvagas för att bli grönt.** Laga det som provet pekar på.
  Inget höjt tak, inget undantag, ingen `--no-verify`. Går det inte: lämna det och säg det.
- **Det som måste gälla ska en maskin kontrollera, helst i CI.** Lokala hookar gäller
  bara på den maskin där de är installerade. En regel i en textfil är en påminnelse.
- **Riskabla ändringar granskas av en annan modell än den som skrev dem.** Dit räknas
  data, pengar, säkerhet, personuppgifter och publicering. Granskningen ersätter varken
  prov eller människa: två modeller kan vara eniga och ha fel.

## Vem bestämmer

**Fråga aldrig om lov för** att läsa, köra prov, skapa gren, committa på den, pusha den
eller öppna en PR.

**Förbered, lägg fram och stanna före:**

- sammanslagning i ett kodrepo, om repots egna regler inte säger att sessionen får göra det
- publicering, driftsättning och ändringar i skarp data
- köp, nya konton och nya hemligheter
- radering som inte går att ångra
- att lossa ett prov eller ändra den här filen

I det här repot får sessionen själv slå ihop en PR som bara rör lägesfiler, beslut och
lärdomar i ett projekt, `PROJEKT.md`, `LARDOMAR.md` och `BACKLOGG.md`.

Är uppgiften oklar på ett sätt som ändrar resultatet: ställ en fråga och arbeta vidare
med det som inte beror på svaret.

## Säkerhet

- **Inga hemligheter i git**, inte heller i privata repon. Skriv vilken hemlighet som
  behövs och var den sätts, aldrig värdet.
- **Nya repon är privata.** En gren i ett publikt repo är publik.
- **Inget arbetsmaterial från arbetsgivare eller uppdragsgivare och inga personuppgifter**
  hör hemma här. Molnmodeller läser repot.
- Prosan i kodrepon (PR, commit, kommentarer) är kort och saklig, säger vad och varför,
  och hänvisar inte hit.

## Praktiskt

- Skriv så att en utomstående förstår. Kod följer språket i filen.
- Kör aldrig kommandon som öppnar en editor (`git commit` utan `-m`, `git rebase -i`).
- **Nytt projekt:** eget privat repo, filerna i [`projekt/_mall/`](projekt/_mall/) och en
  rad i `PROJEKT.md`. Det ska ha användardokumentation och installationsanvisning.
- **Når du inte det här repot:** följ kodrepots egna filer och säg i svaret att handoff
  inte lästes.
- Lägger du till en regel här: ta bort en, eller visa att en maskin inte kan kontrollera den.
