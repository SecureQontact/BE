# Documentazione visiva — Rubrica con Chiamata Protetta

Diagrammi ad alto livello per capire il sistema da più angolazioni.
Sono **diagrammi UML standard**, organizzati secondo il modello di viste **"4+1"**
(il più usato in ingegneria del software: Logica, Processo, Sviluppo, Fisica + Scenari).

| File | Tipo di diagramma (modello) | A cosa serve / quale vista |
|---|---|---|
| `1_architettura.png` | **Component / Layered diagram** (vista logica-sviluppo, stile C4) | i 3 livelli: client → backend → dominio/DB, e il confine "il numero non esce mai" |
| `2_casi_uso.png` | **Use Case diagram (UML)** | *scenari*: chi (attori) fa cosa (Studente/Docente/Admin) |
| `3_classi_dominio.png` | **Class diagram (UML)** (vista logica) | value object + modelli e le loro relazioni |
| `4_stati_permesso.png` | **State Machine diagram (UML)** (vista comportamentale) | ciclo di vita del permesso: PENDING→APPROVED→EXPIRED/REVOKED/REJECTED |
| `5_sequenza_chiamata.png` | **Sequence diagram (UML)** (vista di processo / runtime) | il flusso dinamico: richiesta → approvazione → chiamata protetta |
| `6_er_database.png` | **Entity-Relationship diagram** (vista dati) | tabelle e relazioni nel database |

Ogni immagine ha accanto il suo sorgente `.mmd` (Mermaid): se cambi il progetto,
modifichi il testo e rigeneri l'immagine, senza ridisegnarla a mano.

## Quali "modelli" ho usato e perché
- **UML** è lo standard de-facto per documentare il software → use case, class, sequence, state machine.
- **ER** per i dati (tabelle).
- **Component/Layered (stile C4)** per l'architettura, perché mostra subito i confini di sicurezza.
- Framing con il **modello 4+1 views** (Kruchten): ogni diagramma copre una "vista" diversa,
  così nessuno deve tenere tutto in testa in un colpo solo.
