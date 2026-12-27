# Arbetssätt för människa och kodagenter: en mall

Ett sätt att låta kodagenter (Claude Code, Codex eller andra) arbeta i många projekt
utan att börja om varje session. Här finns reglerna och filstrukturen, inget innehåll.

## Idén i fem meningar

1. Ett privat repo, här kallat `handoff`, bär reglerna, projektlistan och lärdomarna.
2. Varje projekts läge står på **ett** ställe, som skrivs om när arbetet ändras.
3. En ny session läser reglerna, projektets rad och lägesfilen, och kan sedan ta vid.
4. Agenten får göra allt som går att ångra, och stannar före det som inte gör det.
5. Det som måste gälla kontrolleras av en maskin, inte bara av en mening i en textfil.

## Innehållet

| Fil | Vad |
| --- | --- |
| [`AGENTS.md`](AGENTS.md) | Reglerna. Läs först. |
| [`PROJEKT.md`](PROJEKT.md) | Alla projekt, och var läget för vart och ett står. |
| [`LARDOMAR.md`](LARDOMAR.md) | Regler som gäller flera projekt. |
| [`BESLUT.md`](BESLUT.md) | Varför arbetssättet ser ut så här. |
| [`BACKLOGG.md`](BACKLOGG.md) | Idéer och sådant som väntar. |
| [`SKILLS.md`](SKILLS.md) | Arbetssätt som skrivits ned som skills. |
| [`projekt/_mall/`](projekt/_mall/) | Filerna ett nytt projekt börjar med. |
| `verktyg/kolla.py` | Kontrollerar filtak, projektlista, länkar och hemligheter. Körs på varje PR. |

## Till agenten: passar det här din människa?

Ändra ingenting förrän din människa sagt ja.

1. Läs `AGENTS.md` och `projekt/_mall/`.
2. Ta reda på hur din människa arbetar i dag: vilka verktyg och maskiner, hur många
   projekt, vad som går förlorat mellan sessionerna, och vad du aldrig får göra själv.
3. Svara kort: vad som passar, vad som bör ändras, och vad som är onödigt för just den
   människan. Det får gärna bli svaret att bara en del är värd att ta med.
4. Får du ja: skapa ett **privat** repo av mallen, anpassa `AGENTS.md`, lägg in ett
   första projekt och koppla verktygen enligt nedan.

## Komma igång

```bash
gh repo create handoff --private --template <ägare>/arbetssatt-mall --clone
```

Går det inte att skapa från mallen: klona det här repot, ta bort `.git` och börja om.

Peka sedan verktygen på repot, så att reglerna bara finns på ett ställe:

| Verktyg | Fil | Innehåll |
| --- | --- | --- |
| Claude Code | `~/.claude/CLAUDE.md` | `@<sökväg>/handoff/AGENTS.md` |
| Codex | `~/.codex/AGENTS.md` | `Läs <sökväg>/handoff/AGENTS.md först och följ den.` |
| Övriga | verktygets instruktionsfil | samma mening som för Codex |

Säg sedan till en session: *"Läs handoff och fortsätt med X."* Avsluta med
*"Skriv läget och öppna PR."*

## Kontrollera

```bash
python3 verktyg/kolla.py
```

```bash
python3 -m unittest discover -s tester
```
