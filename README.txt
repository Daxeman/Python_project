Daniel Acs DEV25M

Datorprylar & Order Simulator

Beskrivning

Ett enkelt terminalbaserat Python-program som simulerar ett mindre ordersystem.
Användaren kan välja en produkt, ange antal och programmet räknar ut ett totalpris samt
sparar ordern som en Json-fil.

Programmet innehåller

- klasser och objekt
- funktioner och metoder
- filhantering (JSON)
- felhantering
- tester

Programflöde

Programmet arbetar i tre steg:

1. Start/initialisering

När programmet startar visas en lista över tillgängliga produkter och deras pris.

2. Användarens interaktiva val:

-Väljer vilken produkt som ska beställas
-Anger antal

Programmet validerar inmatningen så att felaktiga värden inte kraschar programmet.

3. Avslutning

Programmet räknar ut totalpris och visar en sammanställning av beställningen.

Ordern sparas i db.json och användaren får frågan om programmet ska köras igen.

Spara data

Alla körningar sparas i en JSON-fil som heter db.json

När programmet körs kan tidigare sparade ordrar läsas in och visas.

Projektstruktur

PythonProject/

├── main.py
├── order.py
├── storage.py
├── db.json
├── test_order.py
├── README.txt
├── requierments.txt


Beskrivning av filer:

- main.py
Startar programmet och hanterar interaktionen med användaren.

- order.py
Innehåller klassen `Order` som hanterar orderlogik och beräkning av totalpris.

- storage.py
Ansvarar för att spara och läsa data från JSON-filen.

- test_order.py
Innehåller tester som verifierar att beräkningarna fungerar korrekt.


Installation

1. Installera Python.

Kontrollera installationen i Terminalen:

--> python --version

2. Installera beroenden:

--> pip install -r requirements.txt


Köra programmet

Starta programmet genom att köra:

--> python main.py


Programmet körs i terminalen och guidar användaren genom beställningen.


Köra tester

Tester körs med pytest.

Installera pytest:

--> pip install pytest

Kör testerna:

--> pytest


Testerna kontrollerar att:

- totalpriset beräknas korrekt
- olika antal ger olika resultat


Felhantering

Programmet använder try/except för att hantera felaktig inmatning.

Exempel:

- Om användaren skriver text istället för ett tal
- Om ett ogiltigt val görs i menyn

Programmet visar då ett felmeddelande och ber användaren försöka igen.


Requirements.txt

Den listar externa Python-bibliotek som behövs för projektet. Mitt program använder bara
standardbibliotek så inga extra paket behöver installeras.


Loggbok

Jag har genom detta projekt lärt mig att bättre förstå:

- objektorienterad programmering i Python
- filhantering med JSON