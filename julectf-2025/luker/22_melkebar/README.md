# Melkebar

Etter en lang dag så gjør det seg godt med litt melk. Tok et raskt søk for å prøve å finne noen melkebarer jeg kunne besøke. Den eneste jeg fant var denne, som dessverre er permanent stengt. Men hvor lå den?

Flagget er bygningen der melkebaren lå, i formatet JUL{Byggningens navn}, der bygningens navn er bestemt av tittelen på norsk Wikipedia-siden til bygningen. For eksempel om bygningen var [Eiffeltårnet](https://no.wikipedia.org/wiki/Eiffelt%C3%A5rnet) ville flagget vært JUL{Eiffeltårnet}.

[⬇️ melkebar.png](./melkebar.png)

# Writeup

An OSINT challenge, what I find out is that it is most likely a milk bar in Germany, based on the German text on the signs: "Milch-Trinkhalle" (Milk drinking hall) and "Bayerische" (Bavarian). Also "Tabakwaren" (Tobacco products) and "Graf" (a brand name).

But I'm unable to find this exact image online anywhere. Kinda gave up on this one and asked ChatGPT for tips, it suggested that it was a Train Station. After looking for a hour on different train stations I gave up and asked ChatGPT again. I could not find out any location that looks like this. 

Here is the reasoning ChatGPT used to find the answer:

### ChatGPT Summary

Here is how it can be found **systematically**, without guessing:

1. **Language clues on the signs**
   - *Milch-Trinkhalle* + *Bayerische Milchversorgung* → Bavaria, pre-/mid-20th century.
   - *Tabakwaren* + *Graf* → typical kiosk found in railway stations or transit hubs.

2. **Architecture**
   - Arched openings with a continuous row of kiosks built into a massive stone façade.
   - Clearly not modern → rules out Berlin Hauptbahnhof (opened 2006).
   - Not a free-standing square or pavilion → rules out plazas like Karlsplatz.

3. **Function**
   - Milk bars of this type were almost exclusively placed:
     - inside **large railway stations**
     - or in **major transport terminals**.

4. **Wikipedia constraint**
   - The building must have a **Norwegian Wikipedia article**.
   - It must be a **building**, not a square or area.
   - Limited language coverage (not a major global tourist landmark).

5. **Elimination**
   - München Hauptbahnhof → too well known, too many languages.
   - Oberpollinger → department store, wrong function.
   - Stachus-related buildings → no Norwegian article for the specific structure.

6. **Match**
   - **Nürnberg Hauptbahnhof**:
     - Historic Bavarian main station
     - Documented *Milch-Trinkhalle* kiosk presence
     - Has a Norwegian Wikipedia article
     - Limited language coverage

### /end chatgpt

So the answer is Nürnberg Hauptbahnhof. I tried to verify this by looking at old images or google maps but could not find the location or architecture. But trusting ChatGPT's reasoning here and submitting the flag. Voila! It was correct.

# Flag

```
JUL{Nürnberg Hauptbahnhof}
```