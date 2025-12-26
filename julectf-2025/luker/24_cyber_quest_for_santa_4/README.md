# Cyber Quest for Santa 4

Cyber, Cyber! Cyberoppdraget for å redde Cyberlandslagsnissen og selve julen nærmer seg slutten!

Etter å ha spist seg mette på melk og julekjeks ser Cyber og Rudolf noe reise seg i horisonten. Langt der fremme glitrer et gigantisk is-slott, bygget av ren kode og frost. De vet begge hva det betyr.

Der finner de Cyberlandslagsnissen!

Uten å nøle setter de av gårde, sammen med reinsdyrene, så raskt beina bærer dem gjennom den digitale snøen. Til slutt når de frem til portene av slottet – og idet de åpnes, møter de noen svært kjente fjes.

Patchlaus Per og Sniffersen...

[🔗 https://cyber-quest-for-santa-4.julec.tf](https://cyber-quest-for-santa-4.julec.tf)

# Writeup

Opening the game I found the javascript file for it and ran it through my [substitute_js.py](./substitute_js.py) to replace all `new TextDecoder` with ascii text and as a bonus add the substituted text to the comments. This spit out [fixed_game.js](./fixed_game.js). Now I just played the game seeing what roadblocks I met on my way.

![misconfigured switches](./assets/misconfigured_switch.png)

Oh I have to flip both switches at the same time! Lets see about how we can bypass this. Uhm, actually I could just flip them easy myself. The NPC's claimed misconfiguration. Oh well, next challenge:

![switch rejected](./assets/rejected_switch.png)

Well this one had a challenge. I found the text from Cyber in the source:

```js
onSwitchReject: e => {
    let t = Number(e.id);
    if (!Number.isFinite(t))
        return;
    if (t == 3 || t == 4)
        try {
            n && !n.open && (i.play(`idle`),
            n.say([{
                name: "Cfpme"  /* "Cyber" */,
                   /* "The switch signal was rejected... Hmm. We might need to check the signal as to why." */
                text: "Xkm qdhxck qhvitb dtq emnmcxmw... Kzz. Dm zhvkx immw xu ckmcr xkm qhvitb tq xu dkf." 
            }]))
        } catch {}
```

So I thought maybe I just can search for the flag in text instead of playing the game. So searched for `flag` and found this:

```js
/* "It seems that they changed the 'isAuthorized' flag from false to true?!" */
text: "Hx qmmzq xktx xkmf cktivmw xkm 'hqTsxkuehgmw' jbtv jeuz jtbqm xu xesm?!"  
```

Then searching for `isAuthorized` I found this

```js
sendSwitch: e => {
    _({
        type: `switch`,
        id: e,
        isAuthorized: !1
    })
}
```

Now replacing !1 with true I could pass the challenge. Now i had a gap in the game:

![gap](./assets/gap.png)

To fix this I found the object for the player:

```js
i = b.add([b.sprite("player"), b.pos(972, 2671), b.anchor("center"), b.scale(1), b.area({
    scale: .5
}), b.body(), "player"]),
```

To bypass collision tests we can remove `b.body()` and I could easily pass the gap.

![rejected](./assets/rejected_switch_2.png)

Now I reached a new rejected switch, here I struggeled but I found this text:

```
n.say([
  {
    name: "Otxckbtsq Ome" /* "Patchlaus Per" */,
    text: "Iu... iux tvthi!" /* "No... not again!" */,
  },
  {
    name: "Otxckbtsq Ome" /* "Patchlaus Per" */,
    /* "How did they manage to guess that you need to set both 'isAuthorized' and 'superSecretBooleanFlag' to true for the switch to work?! That was our final layer of defense!" */
    text: "Kud whw xkmf ztitvm xu vsmqq xktx fus immw xu qmx puxk 'hqTsxkuehgmw' tiw 'qsomeQmcemxPuubmtiJbtv' xu xesm jue xkm qdhxck xu duer?! Xktx dtq use jhitb btfme uj wmjmiqm!", 
  },
  {
    name: "Qihjjmeqmi" /* "Sniffersen" */,
    text: "Xkmf zsqx pm tpbm xu emtw use xkusvkxq tx xkhq ouhix..." /* "They must be able to read our thoughts at this point..." */,
  },
  {
    name: "Otxckbtsq Ome" /* "Patchlaus Per" */,
    text: "Dm'em usx uj wuueq... tiw usx uj qdhxckmq..." /* "We're out of doors... and out of switches..." */,
  },
  {
    name: "Otxckbtsq Ome" /* "Patchlaus Per" */,
    text: "Urtf. Urtf. Dm vham so!" /* "Okay. Okay. We give up!" */,
  },
]).then(() => {
  u = i;
});
```

Seems like this is the final hurdle, I need to set both ìsAuthorized and superSecretBooleanFlag to true. Looking for `superSecretBooleanFlag` I found nothing else in the code. I tried looking for the flag then I discovered the websocket connection. I also noticed it seems like that sendSwitch function from earlier sent to websocket to verify that I could flip it, So I tried to add the super secret boolean flag to the sendSwitch function:

```js
sendSwitch: (e) => {
  _({
    type: `switch`,
    id: e,
    isAuthorized: true,
    superSecretBooleanFlag: true,
  });
};
```

Now I could pass the final switch and go to santa and get the flag! Merry Christmas! 

I also got the firstblood on this one :)

![alt text](./assets/firstblood.png)

# Flag

```
JUL{th4nks_f0r_pl4y1ng_JuleCTF2025!!!}
```