# Lagerhanterare

Ett terminalbaserat lagerhanteringssystem byggt i **Python** for att hålla koll på produkter i en gaming-webshop.

## Vad gör programmet?

Programmet körs direkt i terminalen och låter dig hantera ett helt produktlager utan att behöva öppna nån webbsida eller databas. Allt sker via en smidig meny i terminalen med färgkodad output så det faktiskt är nice att använda.

Du kan:
- **Se alla produkter** i en snygg tabell med pris och lagersaldo
- **Söka** efter produkter på namn
- **Kolla detaljer** på en specifik produkt (inköpspris, utgångspris, marginal, lagersaldo osv)
- **Lägga till** nya produkter
- **Ändra** lagersaldo, pris eller beskrivning på befintliga produkter
- **Ta bort** produkter

## Teknik

| Vad | Hur |
|-----|-----|
| Språk | Python 3 |
| Data | CSV-fil (`produkter.csv`) |
| UI | ANSI-färger i terminalen |
| Beroenden | Inga externa - bara Python standardbibliotek (`csv`, `os`, `sys`) |

Datan sparas i en enkel CSV-fil som programmet läser och skriver till. Inga databaser, inga servrar, inga dependencies att installera. Bara ren Python.

## Kör igång

```bash
python main.py
```

Det är allt. Menyn guidar dig resten av vägen.

## Produkterna

Lagret är laddat med gaming-hårdvara som finns på riktigt - konsoler, kontroller, möss, tangentbord, grafikkort, headsets och mer. Priserna är baserade på ungefärliga marknadspriser i SEK.
