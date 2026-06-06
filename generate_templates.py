#!/usr/bin/env python3
"""
organic_certification_toolkit/generate_templates.py

Genera due template di documentazione per la certificazione biologica in Europa:
  1. Checklist per Audit Biologico (Regolamento EU 2018/848)
  2. Registro di Tracciabilità Biologica

Uso:
  python generate_templates.py [--output-dir DIR]

I file vengono stampati a terminale e salvati in formato .txt nella directory
specificata (default: ./output).
"""

import os
import argparse
from datetime import datetime

CHECKLIST_TEMPLATE = r"""
================================================================================
         CHECKLIST PER AUDIT BIOLOGICO — Regolamento EU 2018/848
================================================================================

INFORMAZIONI GENERALI
--------------------------------------------------------------
Azienda agricola: _______________________________________
Codice operatore biologico: ______________________________
Data audit: _____________________________________________
Auditore / Organismo di controllo: ________________________
Tipo audit: [ ] Annuale  [ ] Sporadico  [ ] Pre-certificazione

1. GESTIONE DELLA PRODUZIONE
--------------------------------------------------------------
[ ] 1.1  Piano di produzione biologica aggiornato e disponibile
[ ] 1.2  Registro delle attività agricole (lavorazioni, semine, raccolti)
[ ] 1.3  Mappa delle parcelle con codici identificativi
[ ] 1.4  Rotazione colturale documentata (min. diversificazione richiesta)
[ ] 1.5  Periodo di conversione rispettato e documentato

2. INPUT AGRICOLI
--------------------------------------------------------------
[ ] 2.1  Elenco dei fertilizzanti/ammendanti autorizzati usati
[ ] 2.2  Documentazione di acquisto (fatture, etichette) per ogni input
[ ] 2.3  Nessun uso di prodotti chimici di sintesi non autorizzati
[ ] 2.4  Registro dosi e date di applicazione dei trattamenti
[ ] 2.5  Prodotti fitosanitari conformi all'Annex II del Reg. EU 2018/848

3. TRATTAMENTI E SANITÀ VEGETALE/ANIMALE
--------------------------------------------------------------
[ ] 3.1  Registro trattamenti fitosanitari (prodotto, dose, parcella, data)
[ ] 3.2  Registro veterinario (per aziende con allevamento)
[ ] 3.3  Alimentazione animale conforme (100% biologica, deroghe documentate)
[ ] 3.4  Vaccinazioni e trattamenti antiparassitari autorizzati
[ ] 3.5  Benessere animale: spazio, accesso al pascolo, pratiche documentate

4. TRACCIABILITÀ E SEPARAZIONE
--------------------------------------------------------------
[ ] 4.1  Sistema di separazione biologico/convenzionale funzionante
[ ] 4.2  Codifica parcelle e lotti chiara e univoca
[ ] 4.3  Registro entrata/uscita prodotti per ogni parcella
[ ] 4.4  Etichettatura conforme (codice organismo di controllo, logo EU)
[ ] 4.5  Documentazione di trasporto e vendita

5. STOCCAGGIO E CONFEZIONAMENTO
--------------------------------------------------------------
[ ] 5.1  Aree stoccaggio separate o identificabili (bio vs convenzionale)
[ ] 5.2  Pulizia e disinfezione con prodotti autorizzati
[ ] 5.3  Registro pulizia impianti di stoccaggio/confezionamento
[ ] 5.4  Materiali di confezionamento conformi

6. DOCUMENTAZIONE E COMUNICAZIONE
--------------------------------------------------------------
[ ] 6.1  Contratto con organismo di controllo attivo e aggiornato
[ ] 6.2  Notifiche annuali di attività presentate
[ ] 6.3  Dichiarazione di conformità disponibile
[ ] 6.4  Archivio documentale accessibile (min. 5 anni)

NOTE / NON CONFORMITÀ RILEVATE:
--------------------------------------------------------------
______________________________________________________________
______________________________________________________________
______________________________________________________________

Firma Auditore: _________________   Firma Operatore: _________________
================================================================================
"""

TRACEABILITY_TEMPLATE = r"""
================================================================================
   REGISTRO DI TRACCIABILITÀ BIOLOGICA — Template Standard EU
================================================================================

ISTRUZIONI: Compilare per ogni lotto di prodotto biologico. Mantenere aggiornato
e conservare per almeno 5 anni. Ogni riga corrisponde a un evento di tracciabilità.

================================================================================
SEZIONE A — PRODUZIONE (Entrata in parcella)
================================================================================
| ID Parcella | Data     | Operazione      | Input usato   | Quantità | Fornitore       | Doc rif. |
|-------------|----------|-----------------|---------------|----------|-----------------|----------|
| P-001       |__/__/____| Semina          | Seme bio IT-01| 50 kg    | BioSeed EU      | FAT-001  |
| P-001       |__/__/____| Fertilizzazione | Compost cert. | 200 kg   | GreenCompost    | FAT-002  |
| P-002       |__/__/____| Trattamento     | Neem oil      | 5 L      | AgriBio Supply  | FAT-003  |
| ...         |          |                 |               |          |                 |          |

================================================================================
SEZIONE B — RACCOLTA (Uscita da parcella)
================================================================================
| ID Parcella | Data     | Prodotto     | Quantità | Destinazione    | Lotto uscita | Doc rif. |
|-------------|----------|--------------|----------|-----------------|---------------|----------|
| P-001       |__/__/____| Orzo bio     | 3 ton    | Stoccaggio A    | LOT-2024-01   | RAC-001  |
| P-002       |__/__/____| Pomodoro bio | 1.5 ton  | Confezionamento | LOT-2024-02   | RAC-002  |
| ...         |          |              |          |                 |               |          |

================================================================================
SEZIONE C — STOCCAGGIO / CONFEZIONAMENTO
================================================================================
| Lotto entrata | Data entr. | Lotto uscita | Data uscita | Quantità | Destinazione   | Doc rif. |
|---------------|------------|--------------|-------------|----------|----------------|----------|
| LOT-2024-01   |__/__/____  | LOT-PKG-01   | __/__/____  | 3 ton    | Distributore X | STO-001  |
| LOT-2024-02   |__/__/____  | LOT-PKG-02   | __/__/____  | 1.5 ton  | Mercato bio    | STO-002  |
| ...           |            |              |             |          |                |          |

================================================================================
SEZIONE D — VENDITA / DISTRIBUZIONE
================================================================================
| Lotto uscita | Data     | Cliente / Destinazione | Quantità | Prezzo/unità | Doc rif. |
|--------------|----------|------------------------|----------|--------------|----------|
| LOT-PKG-01   |__/__/____| Distributore X         | 3 ton    | €/kg _____   | VEN-001  |
| LOT-PKG-02   |__/__/____| Mercato biologico Y    | 1.5 ton  | €/kg _____   | VEN-002  |
| ...          |          |                        |          |              |          |

================================================================================
SEZIONE E — RETROTRACCIABILITÀ (Risalita dal lotto finale alla parcella)
================================================================================
| Lotto finale | Lotto confez. | Lotto raccolta | Parcella origine | Seme/Input origine | Fornitore |
|--------------|---------------|----------------|------------------|--------------------|-----------|
| LOT-PKG-01   | LOT-PKG-01    | LOT-2024-01    | P-001            | Seme bio IT-01     | BioSeed   |
| LOT-PKG-02   | LOT-PKG-02    | LOT-2024-02    | P-002            | Seme bio IT-02     | BioSeed   |
| ...          |               |                |                  |                    |           |

================================================================================
NOTA: Il registro deve consentire la risalita completa da qualsiasi prodotto
fino alla parcella e agli input di origine (one-step forward, one-step back).
================================================================================
"""


def main():
    parser = argparse.ArgumentParser(description="Genera template certificazione biologica EU")
    parser.add_argument("--output-dir", default="./output", help="Directory di output")
    args = parser.parse_args()

    os.makedirs(args.output_dir, exist_ok=True)

    checklist_path = os.path.join(args.output_dir, "checklist_audit_bio.txt")
    traceability_path = os.path.join(args.output_dir, "registro_tracciabilita.txt")

    with open(checklist_path, "w", encoding="utf-8") as f:
        f.write(CHECKLIST_TEMPLATE.strip() + "\n")
    print(f"✔ Checklist salvata: {checklist_path}")
    print(CHECKLIST_TEMPLATE)

    with open(traceability_path, "w", encoding="utf-8") as f:
        f.write(TRACEABILITY_TEMPLATE.strip() + "\n")
    print(f"✔ Registro salvato: {traceability_path}")
    print(TRACEABILITY_TEMPLATE)


if __name__ == "__main__":
    main()
