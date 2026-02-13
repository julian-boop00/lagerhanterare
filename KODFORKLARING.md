# Kodforklaring - Lagerhanteraren

Hej! Den här filen förklarar hur koden i `main.py` fungerar, rad för rad. Programmet är en **lagerhanterare** - alltså ett program som håller koll på produkter i ett lager. Du kan visa, söka, lägga till, ändra och ta bort produkter. All data sparas i en CSV-fil så att det finns kvar nästa gång du startar programmet.

Hela programmet är uppbyggt av **funktioner** - små kodblock som gör en specifik sak var. Funktionerna anropas sedan från en huvudmeny som loopar runt tills du väljer att avsluta.

Låt oss gå igenom allt!

---

## Imports - att hämta in verktyg

```python
import csv
import os
import sys
```

Längst upp i filen **importerar** vi tre moduler. En modul är som en verktygslåda som någon annan redan har byggt åt dig - du slipper skriva all kod själv.

- **`csv`** - Hanterar CSV-filer (Comma Separated Values). CSV är ett enkelt filformat där data lagras som text, separerad med kommatecken. Tänk dig ett Excel-ark fast i ren text.
- **`os`** - Ger dig tillgång till operativsystemet. Vi använder det för att kolla om filer finns, bygga filvägar och rensa terminalen.
- **`sys`** - Ger tillgång till Python-systemet självt. Den importeras här men används faktiskt inte i koden just nu - den finns med ifall man skulle vilja använda den senare.

Alla tre är **inbyggda** i Python, så du behöver inte installera något extra.

---

## ANSI-färger - gör terminalen snygg

```python
RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
CYAN = "\033[36m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
RED = "\033[31m"
MAGENTA = "\033[35m"
WHITE = "\033[97m"
```

Det här är **ANSI escape-koder**. De ser konstiga ut, men de gör något coolt: de ändrar färgen på texten i terminalen!

Så här funkar det: `\033[` är en speciell sekvens som säger till terminalen "nu kommer en instruktion". Siffran efter bestämmer vilken färg eller stil det blir. `[0m` stänger av alla stilar och återställer till normalt.

Exempel: om du skriver `print(f"{RED}Hej!{RESET}")` i Python så kommer "Hej!" att visas i rött i terminalen, och sedan återställs färgen.

Variablerna skrivs med STORA BOKSTÄVER. Det är en konvention (en överenskommelse bland programmerare) som betyder att värdet är en **konstant** - det ska inte ändras under programmets körning.

---

## Variabler och konstanter

```python
FILVÄG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "produkter.csv")
FÄLTNAMN = ["id", "titel", "beskrivning", "inköpspris", "utgångspris", "marginal", "lagersaldo"]
```

### FILVÄG

Den här raden ser krånglig ut, men den bygger bara en sökväg till filen `produkter.csv`. Låt oss bryta ner den inifrån och ut:

1. `__file__` - En speciell Python-variabel som innehåller sökvägen till den fil som körs just nu (alltså `main.py`).
2. `os.path.abspath(__file__)` - Gör sökvägen **absolut** (alltså hela vägen från roten, typ `/Users/julle/lagerhanterare/main.py`).
3. `os.path.dirname(...)` - Tar bort filnamnet och ger bara mappen (`/Users/julle/lagerhanterare/`).
4. `os.path.join(..., "produkter.csv")` - Sätter ihop mappen med filnamnet `produkter.csv`.

Poängen? Nu hittar programmet alltid rätt fil, oavsett från vilken mapp du kör det.

### FÄLTNAMN

Det här är en **lista** (list) med strängar. Den beskriver vilka kolumner som finns i CSV-filen. Den används när vi läser och skriver CSV-filen så att programmet vet vilka fält som hör ihop med vilka värden.

---

## Funktioner - en i taget

### `rensa()`

```python
def rensa():
    """Rensar terminalskärmen."""
    os.system("cls" if os.name == "nt" else "clear")
```

Den här funktionen rensar terminalen, alltså tar bort all gammal text så det ser fräscht ut.

- `os.name == "nt"` kollar om du kör Windows (Windows heter "nt" internt).
- Om ja: kör kommandot `cls` (Windows-kommandot för att rensa terminalen).
- Om nej: kör `clear` (Linux/Mac-kommandot).

Det som ser ut som `"cls" if os.name == "nt" else "clear"` kallas ett **ternärt uttryck** (eller inline if). Det är ett kompakt sätt att välja mellan två värden baserat på ett villkor. Tänk dig det som: "ge mig `cls` om Windows, annars `clear`".

Texten inom `"""..."""` kallas en **docstring** - det är en kort beskrivning av vad funktionen gör. Den visas om du kör `help(rensa)` i Python.

---

### `ladda_produkter(filväg)`

```python
def ladda_produkter(filväg):
    """Läser CSV-filen och returnerar en lista av dicts."""
    produkter = []
    if not os.path.exists(filväg):
        return produkter
    with open(filväg, newline="", encoding="utf-8") as f:
        läsare = csv.DictReader(f)
        for rad in läsare:
            produkter.append({
                "id": int(rad["id"]),
                "titel": rad["titel"],
                "beskrivning": rad["beskrivning"],
                "inköpspris": float(rad["inköpspris"]),
                "utgångspris": float(rad["utgångspris"]),
                "marginal": float(rad["marginal"]),
                "lagersaldo": int(rad["lagersaldo"]),
            })
    return produkter
```

Den här funktionen läser in alla produkter från CSV-filen och ger tillbaka dem som en **lista av dictionaries**.

Steg för steg:

1. `produkter = []` - Skapar en tom lista som vi ska fylla på.
2. `if not os.path.exists(filväg)` - Kollar om filen finns. Om inte, returnerar den den tomma listan direkt.
3. `with open(...) as f` - Öppnar filen. Nyckelordet `with` ser till att filen stängs automatiskt när vi är klara - du behöver aldrig tänka på att stänga den manuellt.
4. `csv.DictReader(f)` - Skapar en läsare som tolkar varje rad i CSV-filen som en **dictionary** (dict).

**Vad är en dictionary?** En dict är som en uppslagsbok. Den lagrar data som par av **nycklar** och **värden**. Tänk dig en produkt:

```python
{"id": 1, "titel": "PlayStation 5 Slim", "inköpspris": 4200.0}
```

Här är `"id"`, `"titel"` och `"inköpspris"` nycklar, och `1`, `"PlayStation 5 Slim"` och `4200.0` är deras värden. Du kommer åt ett värde genom att skriva `produkt["titel"]`.

5. `for rad in läsare` - Loopar igenom varje rad i CSV-filen.
6. `.append({...})` - Lägger till en ny dict i listan. Notera att vi konverterar värdena till rätt typ: `int()` för heltal, `float()` för decimaltal. Det behövs eftersom allt i en CSV-fil är text (strängar) från början.

---

### `spara_produkter(filväg, produkter)`

```python
def spara_produkter(filväg, produkter):
    """Skriver listan av dicts till CSV-filen."""
    with open(filväg, "w", newline="", encoding="utf-8") as f:
        skrivare = csv.DictWriter(f, fieldnames=FÄLTNAMN)
        skrivare.writeheader()
        skrivare.writerows(produkter)
```

Den här funktionen gör motsatsen till `ladda_produkter` - den tar listan av dicts och skriver tillbaka dem till CSV-filen.

- `"w"` i `open()` betyder att vi öppnar filen i **write-mode** (skrivläge). Det skriver över allt som fanns innan.
- `csv.DictWriter` skapar en skrivare som vet vilka kolumner som ska finnas (tack vare `FÄLTNAMN`).
- `writeheader()` skriver rubrikraden (kolumnnamnen).
- `writerows(produkter)` skriver alla produkter på en gång.

---

### `beräkna_marginal(inköpspris, utgångspris)`

```python
def beräkna_marginal(inköpspris, utgångspris):
    """Returnerar marginal i procent."""
    if utgångspris == 0:
        return 0.0
    return round(((utgångspris - inköpspris) / utgångspris) * 100, 1)
```

Beräknar **marginalen** - alltså hur stor del av priset som är vinst.

Formeln: `(utgångspris - inköpspris) / utgångspris * 100`

Exempel: Om du köper in en grej för 4200 kr och säljer den för 6490 kr:
- Vinst: 6490 - 4200 = 2290 kr
- Marginal: 2290 / 6490 * 100 = 35.3%

`round(..., 1)` avrundar resultatet till en decimal.

Kollen `if utgångspris == 0` finns för att undvika division med noll - det kraschar annars programmet.

---

### `nästa_id(produkter)`

```python
def nästa_id(produkter):
    """Returnerar nästa lediga ID."""
    if not produkter:
        return 1
    return max(p["id"] for p in produkter) + 1
```

Ger nästa lediga ID-nummer för en ny produkt.

- Om listan är tom: returnera 1 (första produkten).
- Annars: hitta det högsta ID:t som finns och lägg till 1.

`max(p["id"] for p in produkter)` är ett **generator expression** - en kompakt loop som plockar ut alla ID:n ur produktlistan och `max()` hittar det största.

---

### `formatera_pris(pris)`

```python
def formatera_pris(pris):
    """Formaterar pris med mellanslag som tusental-separator."""
    heltal = int(pris)
    s = f"{heltal:,}".replace(",", " ")
    return f"{s} kr"
```

Gör priset snyggt att läsa:

1. `int(pris)` - Tar bort decimaler (4200.0 blir 4200).
2. `f"{heltal:,}"` - Det här är en **f-string** med formatering. `:,` lägger in kommatecken som tusentalsseparator: `4200` blir `"4,200"`.
3. `.replace(",", " ")` - Byter ut kommatecken mot mellanslag (svensk standard): `"4 200"`.
4. Lägger till `" kr"` på slutet.

**Vad är en f-string?** Det är en sträng som börjar med `f` före citattecknet. Inuti klammerparenteser `{}` kan du stoppa in Python-uttryck som beräknas direkt:

```python
namn = "Julle"
print(f"Hej {namn}!")  # Skriver ut: Hej Julle!
```

---

### `visa_alla(produkter)`

```python
def visa_alla(produkter):
    """Visar alla produkter i en tabell."""
    rensa()
    if not produkter:
        print(f"\n{RED}Inga produkter i lagret.{RESET}\n")
        return
    print(f"\n{BOLD}{WHITE}{'ID':<5}| {'Titel':<30}| {'Pris':<12}| {'Lager':<6}{RESET}")
    print(f"{DIM}{'-' * 5}|{'-' * 31}|{'-' * 13}|{'-' * 7}{RESET}")
    for p in produkter:
        print(
            f"{WHITE}{p['id']:<5}{RESET}| "
            f"{CYAN}{p['titel']:<30}{RESET}| "
            f"{GREEN}{formatera_pris(p['utgångspris']):<12}{RESET}| "
            f"{YELLOW}{p['lagersaldo']:<6}{RESET}"
        )
    print()
```

Visar alla produkter i en snygg tabell.

Några saker att lägga märke till:

- **`{värde:<5}`** - Det här är f-string-formatering. `<5` betyder "vänsterjustera och gör fältet minst 5 tecken brett". Det gör att kolumnerna blir raka.
- **`'-' * 5`** - Multiplicerar strängen `"-"` med 5, vilket ger `"-----"`. Skapar en snygg avdelare.
- **`for p in produkter`** - Loopar igenom varje produkt och skriver ut en rad.

Om listan är tom skrivs ett felmeddelande ut istället, och funktionen avslutas med `return`.

---

### `visa_detaljer(produkt)`

```python
def visa_detaljer(produkt):
    """Visar alla fält för en produkt."""
    rensa()
    print(f"\n{BOLD}{CYAN}=== {produkt['titel']} ==={RESET}")
    print(f"  {DIM}ID:{RESET}           {WHITE}{produkt['id']}{RESET}")
    print(f"  {DIM}Beskrivning:{RESET}  {WHITE}{produkt['beskrivning']}{RESET}")
    print(f"  {DIM}Inköpspris:{RESET}   {GREEN}{formatera_pris(produkt['inköpspris'])}{RESET}")
    print(f"  {DIM}Utgångspris:{RESET}  {GREEN}{formatera_pris(produkt['utgångspris'])}{RESET}")
    print(f"  {DIM}Marginal:{RESET}     {MAGENTA}{produkt['marginal']}%{RESET}")
    print(f"  {DIM}Lagersaldo:{RESET}   {YELLOW}{produkt['lagersaldo']}{RESET}")
    print()
```

Visar all info om en enskild produkt. Inget komplicerat här - det är bara en massa `print()`-anrop med f-strings och färger. Varje fält visas på en egen rad med en etikett (typ "Inköpspris:") i dämpad färg (`DIM`) och värdet i en tydlig färg.

---

### `sök_produkt(produkter, sökterm)`

```python
def sök_produkt(produkter, sökterm):
    """Filtrerar produkter på titel (case-insensitive)."""
    sökterm = sökterm.lower()
    return [p for p in produkter if sökterm in p["titel"].lower()]
```

Söker bland produkter efter titel. Den här funktionen är kort men innehåller ett viktigt koncept: **list comprehension**.

En list comprehension är ett kompakt sätt att skapa en ny lista genom att filtrera en befintlig. Låt oss bryta ner det:

```python
[p for p in produkter if sökterm in p["titel"].lower()]
```

Det här betyder: "Ge mig varje produkt `p` från `produkter`-listan, men bara om söktermen finns i produktens titel." Det är samma sak som att skriva:

```python
resultat = []
for p in produkter:
    if sökterm in p["titel"].lower():
        resultat.append(p)
return resultat
```

Fast på en rad istället för fyra!

`.lower()` gör att sökningen är **case-insensitive** - alltså att "playstation", "PlayStation" och "PLAYSTATION" alla matchar. Båda strängarna konverteras till gemener (små bokstäver) innan jämförelsen.

---

### `läs_float(prompt)` och `läs_int(prompt)`

```python
def läs_float(prompt):
    """Läser ett flyttal från användaren."""
    while True:
        try:
            värde = float(input(f"{BOLD}{YELLOW}{prompt}{RESET}"))
            if värde < 0:
                print(f"{RED}Värdet kan inte vara negativt.{RESET}")
                continue
            return värde
        except ValueError:
            print(f"{RED}Ogiltig inmatning. Ange ett tal.{RESET}")
```

```python
def läs_int(prompt):
    """Läser ett heltal från användaren."""
    while True:
        try:
            värde = int(input(f"{BOLD}{YELLOW}{prompt}{RESET}"))
            if värde < 0:
                print(f"{RED}Värdet kan inte vara negativt.{RESET}")
                continue
            return värde
        except ValueError:
            print(f"{RED}Ogiltig inmatning. Ange ett heltal.{RESET}")
```

De här två funktionerna gör samma sak men för olika typer: `läs_float` läser ett decimaltal och `läs_int` läser ett heltal. Båda har inbyggd **input-validering** - de ser till att användaren inte kan mata in skräp.

Här finns flera viktiga koncept:

**`while True`** - En oändlig loop. Den körs för evigt tills något inuti den säger `return` (hoppa ut ur funktionen) eller `break` (hoppa ut ur loopen). Poängen är att fortsätta fråga användaren tills de ger ett giltigt svar.

**`try/except`** - Felhantering! Koden inuti `try` körs, och om något går fel (ett "exception" kastas) hoppar Python till `except`-blocket istället för att krascha.

Exempel: Om användaren skriver "abc" och vi kör `float("abc")` så kraschar det med ett `ValueError`. Men tack vare `try/except` fångar vi felet och skriver ut ett snällt felmeddelande istället.

**`continue`** - Hoppar tillbaka till början av loopen direkt, utan att köra resten av koden i loopens kropp. Här används det om värdet är negativt - då vill vi fråga igen.

---

### `lägg_till_produkt(produkter)`

```python
def lägg_till_produkt(produkter):
    """Lägger till en ny produkt via input-loop."""
    rensa()
    print(f"\n{BOLD}{CYAN}=== LÄGG TILL PRODUKT ==={RESET}\n")
    titel = input(f"{BOLD}{YELLOW}Titel: {RESET}").strip()
    if not titel:
        print(f"{RED}Titel kan inte vara tom.{RESET}")
        input(f"\n{DIM}Tryck Enter för att fortsätta...{RESET}")
        return
    beskrivning = input(f"{BOLD}{YELLOW}Beskrivning: {RESET}").strip()
    inköpspris = läs_float("Inköpspris (SEK): ")
    utgångspris = läs_float("Utgångspris (SEK): ")
    lagersaldo = läs_int("Lagersaldo: ")
    marginal = beräkna_marginal(inköpspris, utgångspris)

    produkt = {
        "id": nästa_id(produkter),
        "titel": titel,
        "beskrivning": beskrivning,
        "inköpspris": inköpspris,
        "utgångspris": utgångspris,
        "marginal": marginal,
        "lagersaldo": lagersaldo,
    }
    produkter.append(produkt)
    print(f"\n{GREEN}'{titel}' tillagd med ID {produkt['id']}.{RESET}")
    input(f"\n{DIM}Tryck Enter för att fortsätta...{RESET}")
```

Här skapas en ny produkt genom att fråga användaren om all info.

Steg för steg:

1. Rensar skärmen och visar en rubrik.
2. Frågar efter titel. `.strip()` tar bort eventuella mellanslag i början och slutet av texten.
3. Om titeln är tom avbryts funktionen med `return`.
4. Frågar efter beskrivning, priser och lagersaldo (med hjälp av `läs_float` och `läs_int` som vi redan gick igenom).
5. Beräknar marginalen automatiskt.
6. Skapar en ny dict med all info, inklusive ett auto-genererat ID.
7. `.append(produkt)` lägger till den i listan.

`input("Tryck Enter...")` i slutet pausar programmet så du hinner läsa bekräftelsen innan menyn rensas.

---

### `ändra_produkt(produkt)`

```python
def ändra_produkt(produkt):
    """Submeny för att ändra en produkt. Returnerar True om något ändrades."""
    ändrad = False
    while True:
        print(f"{YELLOW}1.{RESET} {WHITE}Ändra lagersaldo{RESET}")
        print(f"{YELLOW}2.{RESET} {WHITE}Ändra pris{RESET}")
        print(f"{YELLOW}3.{RESET} {WHITE}Ändra beskrivning{RESET}")
        print(f"{YELLOW}4.{RESET} {WHITE}Ta bort produkt{RESET}")
        print(f"{YELLOW}5.{RESET} {WHITE}Tillbaka{RESET}")

        val = input(f"\n{BOLD}{YELLOW}Val: {RESET}").strip()

        if val == "1":
            nytt_saldo = läs_int("Nytt lagersaldo: ")
            produkt["lagersaldo"] = nytt_saldo
            ändrad = True
            # ...
        elif val == "2":
            # ...ändra pris...
        elif val == "3":
            # ...ändra beskrivning...
        elif val == "4":
            return "ta_bort"
        elif val == "5":
            break
        else:
            print(f"{RED}Ogiltigt val.{RESET}\n")

    return ändrad
```

Det här är en **submeny** som visas när du tittar på en produkt. Du kan ändra lagersaldo, pris, beskrivning eller ta bort produkten.

Viktiga saker:

- **`while True` med `break`** - Menyn loopar tills användaren väljer "Tillbaka" (val 5) som kör `break`.
- **`ändrad = False`** - En boolean (sant/falskt-variabel) som håller koll på om något faktiskt ändrades. Sätts till `True` när en ändring görs.
- **`return "ta_bort"`** - Om användaren väljer att ta bort, returneras strängen `"ta_bort"` som ett signal-värde. Koden som anropade funktionen kollar efter det.
- **`elif`** - Kort för "else if". Det är ett sätt att kolla flera villkor i rad.

När priset ändras beräknas marginalen om automatiskt med `beräkna_marginal()`.

---

### `ta_bort_produkt(produkter, produkt_id)`

```python
def ta_bort_produkt(produkter, produkt_id):
    """Tar bort produkt med givet ID ur listan."""
    for i, p in enumerate(produkter):
        if p["id"] == produkt_id:
            namn = p["titel"]
            produkter.pop(i)
            print(f"{GREEN}'{namn}' borttagen.{RESET}")
            input(f"\n{DIM}Tryck Enter för att fortsätta...{RESET}")
            return True
    return False
```

Tar bort en produkt ur listan.

- **`enumerate(produkter)`** - En inbyggd funktion som ger dig både **index** (`i`) och **värde** (`p`) när du loopar. Indexet behövs för att veta var i listan produkten ligger.
- **`produkter.pop(i)`** - Tar bort elementet på position `i` ur listan. Det är så du tar bort saker ur en lista i Python.
- Om produkten hittas och tas bort returneras `True`, annars `False`.

---

### `produktdetaljer_meny(produkter)`

```python
def produktdetaljer_meny(produkter):
    """Visar detaljer och redigeringsmeny för en vald produkt."""
    try:
        val = int(input(f"{BOLD}{YELLOW}Ange produkt-ID för detaljer (0 = tillbaka): {RESET}"))
    except ValueError:
        print(f"{RED}Ogiltigt ID.{RESET}\n")
        return

    if val == 0:
        return

    produkt = next((p for p in produkter if p["id"] == val), None)
    if not produkt:
        print(f"{RED}Ingen produkt med ID {val}.{RESET}\n")
        return

    visa_detaljer(produkt)
    resultat = ändra_produkt(produkt)

    if resultat == "ta_bort":
        bekräfta = input(f"{BOLD}{RED}Vill du verkligen ta bort '{produkt['titel']}'? (j/n): {RESET}").strip().lower()
        if bekräfta == "j":
            ta_bort_produkt(produkter, produkt["id"])
```

Det här är navigeringsfunktionen som binder ihop detaljvyn med redigering.

Intressanta delar:

- **`next((p for p in produkter if p["id"] == val), None)`** - Det här är ett smart sätt att hitta en specifik produkt. `next()` tar första resultatet från ett generator expression (en generator liknar en list comprehension men skapar värden on-demand istället för att bygga en hel lista). Om inget hittas returneras `None`.
- Funktionen visar först detaljer, sedan öppnar den ändringsmenyn.
- Om användaren valde "ta bort" i ändringsmenyn, frågas en bekräftelse innan produkten verkligen raderas.

---

### `huvudmeny(produkter)`

```python
def huvudmeny(produkter):
    """Huvudloop med menyval."""
    while True:
        rensa()
        print(f"\n{BOLD}{CYAN}=== LAGERHANTERARE ==={RESET}\n")
        print(f"{YELLOW}1.{RESET} {WHITE}Visa alla produkter{RESET}")
        print(f"{YELLOW}2.{RESET} {WHITE}Sök produkt{RESET}")
        print(f"{YELLOW}3.{RESET} {WHITE}Lägg till produkt{RESET}")
        print(f"{YELLOW}4.{RESET} {WHITE}Avsluta{RESET}")

        val = input(f"\n{BOLD}{YELLOW}Val: {RESET}").strip()

        if val == "1":
            visa_alla(produkter)
            produktdetaljer_meny(produkter)
            spara_produkter(FILVÄG, produkter)
        elif val == "2":
            sökterm = input(f"{BOLD}{YELLOW}Sökterm: {RESET}").strip()
            if not sökterm:
                # ...tom sökterm...
                continue
            resultat = sök_produkt(produkter, sökterm)
            if not resultat:
                # ...inga träffar...
                continue
            visa_alla(resultat)
            produktdetaljer_meny(produkter)
            spara_produkter(FILVÄG, produkter)
        elif val == "3":
            lägg_till_produkt(produkter)
            spara_produkter(FILVÄG, produkter)
        elif val == "4":
            rensa()
            print(f"{GREEN}Hej då!{RESET}")
            break
        else:
            print(f"{RED}Ogiltigt val.{RESET}")
            input(f"\n{DIM}Tryck Enter för att fortsätta...{RESET}")
```

Det här är programmets hjärta - **huvudloopen**. Hela menyn körs i en `while True`-loop som aldrig slutar av sig själv. Den enda vägen ut är val 4 som kör `break`.

Flödet:

1. Rensar skärmen och visar menyn varje varv.
2. Läser användarens val.
3. Beroende på val anropas rätt funktion.
4. `continue` (vid sökning utan term/resultat) hoppar direkt till nästa varv i loopen.
5. `spara_produkter()` anropas efter varje ändring så att data alltid sparas till fil.

Notera att vid sökning visas resultaten men `produktdetaljer_meny()` anropas med hela produktlistan - inte bara sökresultaten. Det gör att du kan välja vilken produkt som helst via ID, inte bara de som matchade sökningen.

---

### `main()`

```python
def main():
    """Entry point."""
    produkter = ladda_produkter(FILVÄG)
    if not produkter:
        print(f"{YELLOW}Varning: Kunde inte ladda produkter från {FILVÄG}{RESET}")
        print(f"{DIM}Startar med tom produktlista.{RESET}\n")
    huvudmeny(produkter)
```

Det här är programmets **startpunkt** (entry point). Den gör två saker:

1. Laddar in alla produkter från CSV-filen.
2. Om inga produkter hittades (tom fil eller filen finns inte) visas en varning.
3. Startar huvudmenyn.

Att ha en `main()`-funktion är bra praxis. Det gör koden renare och lättare att testa.

---

## `if __name__ == "__main__"` - den magiska raden

```python
if __name__ == "__main__":
    main()
```

Den här raden ser du i nästan alla Python-program. Vad den gör:

- `__name__` är en speciell variabel som Python sätter automatiskt.
- Om du kör filen direkt (typ `python main.py`), sätts `__name__` till `"__main__"`.
- Om filen importeras av en annan fil (typ `import main`), sätts `__name__` till `"main"` istället.

Alltså: `if __name__ == "__main__"` betyder "kör bara det här om filen körs direkt, inte om den importeras".

Det är viktigt för att man ibland vill kunna importera funktioner från en fil utan att hela programmet startar.

---

## CSV-filen - hur datan ser ut

All produktdata sparas i filen `produkter.csv`. En CSV-fil är ren text där varje rad är en "rad" i en tabell och kommatecken separerar kolumnerna.

Så här ser det ut:

```
id,titel,beskrivning,inköpspris,utgångspris,marginal,lagersaldo
1,PlayStation 5 Slim,Sony PlayStation 5 Slim med disc-läsare,4200.0,6490.0,35.3,12
2,Xbox Series X,Microsoft Xbox Series X 1TB,3900.0,5790.0,32.6,8
```

Första raden är **rubriker** (headern) - den berättar vad varje kolumn heter. Varje rad efter det är en produkt. Kolumnerna matchar exakt det som står i `FÄLTNAMN`-listan i koden:

| Kolumn | Typ | Beskrivning |
|--------|-----|-------------|
| `id` | heltal | Unikt nummer för varje produkt |
| `titel` | text | Produktens namn |
| `beskrivning` | text | Kort beskrivning |
| `inköpspris` | decimaltal | Vad produkten kostade att köpa in |
| `utgångspris` | decimaltal | Vad produkten säljs för |
| `marginal` | decimaltal | Vinstmarginal i procent |
| `lagersaldo` | heltal | Hur många som finns i lager |

När programmet startar läser `ladda_produkter()` in den här filen och gör om varje rad till en dict. När du gör ändringar (lägger till, ändrar, tar bort) skriver `spara_produkter()` tillbaka hela listan till filen.

---

Det var allt! Nu vet du hur hela lagerhanteraren fungerar, från import till avslut. Om du vill experimentera, prova att lägga till en ny funktion - kanske sortering av produkter efter pris, eller en funktion som visar totalt lagervärde. Lycka till!
