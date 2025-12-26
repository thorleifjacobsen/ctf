# Nisselandslaget (Bonus)

Ånei, jeg glemte å trykke lagre på det vakre bildet jeg redigerte 🙁 alt jeg har nå er en memdump og et skjermbilde av at jeg holder på. Mener å huske at jeg gjemte flagget bak skjegget til hver enkelt, men aner ikke hva det var

https://drive.google.com/file/d/1Y2PE3L-bZU71lHfxddQPGS3nhujCg73p/view?usp=sharing

# Writeup

Starting with this screenshot and a memory dump from Paint.NET

![alt text](skjermbilde.png)

After a bit of research on Paint.NET I found out that the software stored the [layers in memory](https://forums.getpaint.net/topic/124603-ram-and-storage-question-vis-a-vis-number-of-layers/) with a width * height * 4 bytes per pixel in the BGRA format (i found that after googling more).

So I started using HxD to browse the memory until I understood that I was looking for a needle in 1.3GB big heystack. So I thought what do I know?

- The size of the image is 4500x3001 pixels
- Seems like the flag layer starts with transparent rows
- Quick estimate from the screenshot atleast 2/10th of the layers are transparent at the top

With this information I started looking for bytes `00 00 00 00` which indicates transparent pixels. But how many?

![](./assets/layer.png)

I can see 10 whole boxes here, and two of them seems to have nothing on them. So I estimated that 2/10th of the layers are transparent at the top.

So my calculation was: 4500px wide * 4 bytes * (3100px high * 0.2) = 11,160,000 bytes.

Writing a [python script](./solve.py) to search for this pattern in the memory dump gave me an offset where the flag layer hopefully started, now carving out from this offset and saving as a PNG gave me this image:

![](./assets/flag.png)

# Flag

```
JUL{fotogeniske_alver}
```