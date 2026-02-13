import csv
import os
import sys

# ANSI-färger
RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
CYAN = "\033[36m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
RED = "\033[31m"
MAGENTA = "\033[35m"
WHITE = "\033[97m"

FILVÄG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "produkter.csv")
FÄLTNAMN = ["id", "titel", "beskrivning", "inköpspris", "utgångspris", "marginal", "lagersaldo"]


def rensa():
    """Rensar terminalskärmen."""
    os.system("cls" if os.name == "nt" else "clear")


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


def spara_produkter(filväg, produkter):
    """Skriver listan av dicts till CSV-filen."""
    with open(filväg, "w", newline="", encoding="utf-8") as f:
        skrivare = csv.DictWriter(f, fieldnames=FÄLTNAMN)
        skrivare.writeheader()
        skrivare.writerows(produkter)


def beräkna_marginal(inköpspris, utgångspris):
    """Returnerar marginal i procent."""
    if utgångspris == 0:
        return 0.0
    return round(((utgångspris - inköpspris) / utgångspris) * 100, 1)


def nästa_id(produkter):
    """Returnerar nästa lediga ID."""
    if not produkter:
        return 1
    return max(p["id"] for p in produkter) + 1


def formatera_pris(pris):
    """Formaterar pris med mellanslag som tusental-separator."""
    heltal = int(pris)
    s = f"{heltal:,}".replace(",", " ")
    return f"{s} kr"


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


def sök_produkt(produkter, sökterm):
    """Filtrerar produkter på titel (case-insensitive)."""
    sökterm = sökterm.lower()
    return [p for p in produkter if sökterm in p["titel"].lower()]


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
            print(f"{GREEN}Lagersaldo uppdaterat till {nytt_saldo}.{RESET}")
            input(f"\n{DIM}Tryck Enter för att fortsätta...{RESET}")

        elif val == "2":
            print(f"  {DIM}Nuvarande inköpspris:{RESET}  {GREEN}{formatera_pris(produkt['inköpspris'])}{RESET}")
            print(f"  {DIM}Nuvarande utgångspris:{RESET} {GREEN}{formatera_pris(produkt['utgångspris'])}{RESET}")
            vad = input(f"{BOLD}{YELLOW}Ändra (i)nköpspris eller (u)tgångspris? {RESET}").strip().lower()
            if vad == "i":
                produkt["inköpspris"] = läs_float("Nytt inköpspris (SEK): ")
            elif vad == "u":
                produkt["utgångspris"] = läs_float("Nytt utgångspris (SEK): ")
            else:
                print(f"{RED}Ogiltigt val.{RESET}")
                continue
            produkt["marginal"] = beräkna_marginal(produkt["inköpspris"], produkt["utgångspris"])
            ändrad = True
            print(f"{GREEN}Pris uppdaterat. Ny marginal: {MAGENTA}{produkt['marginal']}%{RESET}")
            input(f"\n{DIM}Tryck Enter för att fortsätta...{RESET}")

        elif val == "3":
            ny_beskrivning = input(f"{BOLD}{YELLOW}Ny beskrivning: {RESET}").strip()
            if ny_beskrivning:
                produkt["beskrivning"] = ny_beskrivning
                ändrad = True
                print(f"{GREEN}Beskrivning uppdaterad.{RESET}")
                input(f"\n{DIM}Tryck Enter för att fortsätta...{RESET}")
            else:
                print(f"{RED}Beskrivning kan inte vara tom.{RESET}")

        elif val == "4":
            return "ta_bort"

        elif val == "5":
            break
        else:
            print(f"{RED}Ogiltigt val.{RESET}\n")

    return ändrad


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
                print(f"{RED}Ange en sökterm.{RESET}")
                input(f"\n{DIM}Tryck Enter för att fortsätta...{RESET}")
                continue
            resultat = sök_produkt(produkter, sökterm)
            if not resultat:
                print(f"{RED}Inga produkter matchade '{sökterm}'.{RESET}")
                input(f"\n{DIM}Tryck Enter för att fortsätta...{RESET}")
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


def main():
    """Entry point."""
    produkter = ladda_produkter(FILVÄG)
    if not produkter:
        print(f"{YELLOW}Varning: Kunde inte ladda produkter från {FILVÄG}{RESET}")
        print(f"{DIM}Startar med tom produktlista.{RESET}\n")
    huvudmeny(produkter)


if __name__ == "__main__":
    main()
