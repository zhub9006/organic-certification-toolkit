# 🌿 Organic Certification Toolkit

Toolkit open-source per la certificazione biologica in Europa, conforme al **Regolamento (UE) 2018/848**.
Include checklist per audit biologico, registri di tracciabilità e moduli per paesi EU —
per la comunità agricola europea.

---

## 📋 Contenuto del Toolkit

| File | Descrizione |
|------|-------------|
| `generate_templates.py` | Script Python che genera i template di documentazione |
| `templates/checklist_audit_bio.txt` | Checklist per audit biologico (Reg. EU 2018/848) |
| `templates/registro_tracciabilita.txt` | Registro di tracciabilità biologica (one-step forward/back) |

---

## 🚀 Istruzioni d'uso

### Prerequisiti
- Python 3.8+ installato sul sistema

### Generazione dei template

```bash
# Clona il repository
git clone https://github.com/zhub9006/organic-certification-toolkit.git
cd organic-certification-toolkit

# Genera i template nella directory ./output
python generate_templates.py

# Genera i template in una directory personalizzata
python generate_templates.py --output-dir /percorso/personalizzato
```

Lo script crea due file `.txt` nella directory di output:
- `checklist_audit_bio.txt` — pronto per la compilazione durante l'audit
- `registro_tracciabilita.txt` — pronto per l'uso quotidiano in azienda

### Uso diretto dei template

I template pre-compilati sono disponibili nella directory `templates/` e possono essere
copiati e personalizzati direttamente senza eseguire lo script.

---

## 📚 Riferimenti Scientifici (PubMed)

I seguenti articoli scientifici supportano lo sviluppo e la validazione di questo toolkit:

1. **Meshram, Mansor, Adhikari (2025)** — *Recent advances in organic agriculture: innovations, challenges, and opportunities.*
   Frontiers in Plant Science. **PMID: 41584672**
   > Review cross-regionale su come policy (EU Green Deal), schemi di certificazione e tecnologie
   > influenzano l'adozione dell'agricoltura biologica. Il Green Deal mira al 25% di terra
   > agricola biologica entro il 2030.

2. **Madureira, Nunes, Mata et al. (2026)** — *Cross-National Analysis of Consumer Preferences for Organic Food in Portugal, Spain, and Greece: Socio-Demographic Drivers and Attribute Importance.*
   Foods. **PMID: 41517221**
   > Studio comparativo sulle preferenze dei consumatori biologici in Portogallo, Spagna e Grecia:
   > la certificazione è un driver chiave in Portogallo e Spagna; prezzo e qualità sensoriale
   > dominano in Grecia.

3. **Vanderheyden, Gayot, Van den Broeck (2026)** — *What monitoring, reporting & verification (MRV) systems can reduce costs and enhance scalability of carbon farming?*
   Journal of Environmental Management. **PMID: 41687490**
   > Modelli di costo per sistemi MRV nel carbon farming; rilevante per il framework EU
   > di certificazione della rimozione del carbonio (Carbon Removal Certification Framework).

4. **Farrell, White, Hein et al. (2026)** — *Aligning nature sustainability reporting requirements across national, business and farm scale: lessons from Ireland.*
   Journal of Environmental Management. **PMID: 42190534**
   > Framework SEEA EA per allineare i requisiti di reporting sulla sostenibilità (EEEA, NRR, CSRD)
   > a livello aziendale, nazionale e europeo.

5. **Broothaerts, de Andrade, Hochegger et al. (2026)** — *Long-term monitoring of GMOs in EU food and feed: a multi-national survey to optimize enforcement strategies.*
   GM Crops & Food. **PMID: 42093647**
   > Monitoraggio multi-annuale dei GMO nella catena alimentare EU; rilevante per le strategie
   > di enforcement e separazione bio/convenzionale.

---

## 🏛️ Quadro Normativo

- **Regolamento (UE) 2018/848** — Produzione biologica e labelling dei prodotti biologici
- **Regolamento (UE) 2021/771** — Regole dettagliate per la produzione biologica
- **EU Green Deal / Farm to Fork Strategy** — Obiettivo 25% terra biologica entro 2030
- **CSRD — Corporate Sustainability Reporting Directive** — Reporting sostenibilità

---

## 🤝 Contribuire

Vogliamo costruire un toolkit completo per **tutti i paesi europei**!
Consulta la [issue #1](../../issues/1) per sapere come aggiungere moduli per il tuo paese.

**Come contribuire:**
1. Fork del repository
2. Crea un branch per il tuo modulo (`feature/modulo-ITALIA`)
3. Aggiungi checklist e registri specifici per il tuo paese
4. Apri una Pull Request

---

## 📄 Licenza

MIT License — libero uso, modifica e distribuzione per la comunità agricola.

---

*Costruito con ❤️ per la comunità agricola europea.*