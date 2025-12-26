# Cyber Quest for Santa 1

Cyber, Cyber, du må våkne!

Cyberlandslagsnissen og reinsdyrene hans var på vei tilbake til Nordpolen for å gjøre klar julen da en mystisk digital virvel plutselig trakk dem inn i den digitale verdenen. Heldigvis klarte Rudolf akkurat å slippe unna.

Nå trenger Rudolf din hjelp, Cyber! Som cybersikkerhetsekspert må du hjelpe å bryte inn i den digital verdenen og redde julen!

[🔗 https://cyber-quest-for-santa-1.julec.tf](https://cyber-quest-for-santa-1.julec.tf)

# Writeup

Opened the url and found a canvas(?) based javascript game

![game](assets/game.png)

Found these suspicious messages in the javascript code (here is one):

```javascript
msg: [{
    name: new TextDecoder().decode(new Uint8Array([81, 116, 105, 120, 116, 63, 33])),
    text: new TextDecoder().decode(new Uint8Array([75, 117, 32, 107, 117, 32, 112, 109, 109, 111, 32, 112, 117, 117, 111, 32, 45, 32, 107, 109, 98, 98, 117, 32, 109, 98, 106, 33, 32, 88, 107, 109, 32, 119, 104, 118, 104, 120, 116, 98, 32, 100, 117, 101, 98, 119, 32, 113, 109, 109, 122, 113, 32, 105, 104, 99, 109, 46]))
}
```

These are decimal ascii values. Decoding them all gave gave me this array of weird messages:

```json
[{"name":"Qtixt?!","text":"Ku ku pmmo puuo - kmbbu mbj! Xkm whvhxtb duebw qmmzq ihcm."},{"name":"Qtixt!?","text":"H oemjme hx kmem zuem xkti xkm emtb duebw."},{"name":"Qtixt!?","text":"Xkm uxkme emhiwmmeq qmmzq xu pm minufhiv xkm whvhxtb duebw xkmzqmbamq xuu. Xkmf qkusbw pm jbutxhiv quzmdkmem teusiw kmem."},{"name":"Qtixt!?","text":"Pmmo puuo!"},{"name":"Eswubok","text":"Cfpme! Fus ztwm hx! H dtq qu dueehmw fus'w vmx buqx hi tbb xkhq vbhxckf cuwm!"},{"name":"Eswubok","text":"Qtixt tiw xkm uxkmeq dmem osbbmw hixu xktx imui auexmy. H xehmw xu kubw ui, psx xkm kteimqq qitoomw!"},{"name":"Eswubok","text":"H'z vbtw fus'em kmem... H wui'x riud xkhq duebw bhrm fus wu. Obmtqm kmbo zm jhiw Qtixt!"},{"name":"Eswubok","text":"Hj dm kseef, ztfpm dm cti qxuo dkumame'q xefhiv xu ktcr xkm Itsvkxf-ue-Ihcm Bhqx!"},{"name":"Cuzmx","text":"Cfpme! Uk xktir vuuwimqq. Mamefxkhiv kmem rmmoq qohiihiv tiw qceubbhiv! H xkusvkx H'w pm qxscr juemame!"},{"name":"Cuzmx","text":"Qtixt qmmzq xu pm qxetiwmw ui t xhif euxtxhiv hqbtiw nsqx uame xkmem. Hx buurq bhrm xkm duebw juevux xu jhihqk emiwmehiv hx!"},{"name":"Cuzmx","text":"Dkumame ktcrmw xkm bhqx zsqx pm cuixeubbhiv xkhq dkubm temt... hx jmmbq deuiv, bhrm cueesoxmw kubhwtf ckmme."},{"name":"Cuzmx","text":"Obmtqm... bmx'q jhiw t dtf xu Qtixt pmjuem xkhq obtcm vbhxckmq sq hixu xhif cspmq!"},{"name":"Wtqkme","text":"Cfpme! Fus emtckmw zm nsqx hi xhzm... xtrm xkhq, otex 1 uj xkm jbtv: NSB{b3xq"},{"name":"Wtqkme","text":"Xktirq jue osbbhiv zm usx uj xktx qommw qohetb!"},{"name":"Wticme","text":"Cfpme! Fus qxuoomw zf miwbmqq qohi! Kmem, obmtqm xtrm xkhq, otex 2 uj xkm jbtv: _q4a3_4bb"},{"name":"Wticme","text":"H rimd fus'w vbhwm hi xu kmbo!"},{"name":"Oeticme","text":"Cfpme! Fus qtamw zm jeuz xkuqm oeticm-buuoq! Xkhq hq jue fus, otex 3 uj xkm jbtv: _xk4z_e31iw33eq_"},{"name":"Oeticme","text":"Fus tbdtfq btiw ui fuse jmmx... sibhrm zm."},{"name":"Ahymi","text":"Cfpme! Fus sijeugm zm tx btqx-xtrm xkhq, otex 4 uj xkm jbtv: 4iw_z4fp3_"},{"name":"Ahymi","text":"Fus'em tq qbhcr tq t wmpsv otxck!"},{"name":"Csohw","text":"Cfpme! Fus jusiw zm! Kmem, xkhq hq fuseq, otex 5 uj xkm jbtv: 4bq0_q4ixt"},{"name":"Csohw","text":"Cuiqhwme hx t bhxxbm xktir-fus puuqx!"},{"name":"Wuiime","text":"Cfpme! Fus osbbmw zm usx uj xktx qxtxhc qxuez, xtrm xkhq, otex 6 uj xkm jbtv: _j0e_xk1q_"},{"name":"Wuiime","text":"Fus'em t emtb bhjmqtame!"},{"name":"Pbhxgmi","text":"Cfpme! Fus peurm xkm btv buuo! Xkhq pmbuivq xu fus iud, otex 7 uj xkm jbtv: cke1qxz4q}"},{"name":"Pbhxgmi","text":"Ptcr xu jsbb oudme, xktirq xu fus!"}]
```

Talking to one of the raindeers in the game gave me this message:

![alt text](assets/raindeer.png)

My guess is that I'm supposed to find all raindeers and get parts of the flag from them by either bypassing the walking restriction (fly) or reaching them in other ways. My way is extracting the messages from the javascript code.

After trying a few different decodings, I took a look at the charset used in the code:

![charset](assets/charset.png)

Funnily enough, it looks it's just a plain character substitution cipher. `ABC` becomes `VLC` and so on. I used ChatGPT to extract all the characters from the charset

```
 !"#$%&'()*+,-./0123456789:;<=>?@VLCWRYZINFHQEJPBSKUAOGDTXM[\]^_`vlcwryzinfhqejpbskuaogdtxm{|}~
```

Then a small javascript to decode all the messages:

```javascript
const charset = " !\"#$%&'()*+,-./0123456789:;<=>?@VLCWRYZINFHQEJPBSKUAOGDTXM[\\]^_`vlcwryzinfhqejpbskuaogdtxm{|}~";
const messages = []; // Redacted for brevity, see above for full array
const decode = (input) => {
    let output = "";
    for (const idx in input) {
        const cc = input.charCodeAt(idx);
        output += charset[cc - 32];
    }
    return output;
}

for (const message of messages) {
    console.log(`${decode(message.name)}: ${decode(message.text)}`);
}
```

```
Santa?!: Ho ho beep boop - hello elf! The digital world seems nice.
Santa!?: I prefer it here more than the real world.
Santa!?: The other reindeers seems to be enjoying the digital world themselves too. They should be floating somewhere around here.
Santa!?: Beep boop!
Rudolph: Cyber! You made it! I was so worried you'd get lost in all this glitchy code!
Rudolph: Santa and the others were pulled into that neon vortex. I tried to hold on, but the harness snapped!
Rudolph: I'm glad you're here... I don't know this world like you do. Please help me find Santa!
Rudolph: If we hurry, maybe we can stop whoever's trying to hack the Naughty-or-Nice List!
Comet: Cyber! Oh thank goodness. Everything here keeps spinning and scrolling! I thought I'd be stuck forever!
Comet: Santa seems to be stranded on a tiny rotating island just over there. It looks like the world forgot to finish rendering it!
Comet: Whoever hacked the list must be controlling this whole area... it feels wrong, like corrupted holiday cheer.
Comet: Please... let's find a way to Santa before this place glitches us into tiny cubes!
Dasher: Cyber! You reached me just in time... take this, part 1 of the flag: JUL{l3ts
Dasher: Thanks for pulling me out of that speed spiral!
Dancer: Cyber! You stopped my endless spin! Here, please take this, part 2 of the flag: _s4v3_4ll
Dancer: I knew you'd glide in to help!
Prancer: Cyber! You saved me from those prance-loops! This is for you, part 3 of the flag: _th4m_r31nd33rs_
Prancer: You always land on your feet... unlike me.
Vixen: Cyber! You unfroze me at last-take this, part 4 of the flag: 4nd_m4yb3_
Vixen: You're as slick as a debug patch!
Cupid: Cyber! You found me! Here, this is yours, part 5 of the flag: 4ls0_s4nta
Cupid: Consider it a little thank-you boost!
Donner: Cyber! You pulled me out of that static storm, take this, part 6 of the flag: _f0r_th1s_
Donner: You're a real lifesaver!
Blitzen: Cyber! You broke the lag loop! This belongs to you now, part 7 of the flag: chr1stm4s}
Blitzen: Back to full power, thanks to you!
```

From that I could extract the flag parts:


# Flag

```
JUL{l3ts_s4v3_4ll_th4m_r31nd33rs_4nd_m4yb3_4ls0_s4nta_f0r_th1s_chr1stm4s}
```