# SeekerOfRuin

Hey You! Can you find out what this means? The flag is a bit wierd, regex is helping you. Type what you find

[⬇️ SeekerOfRuin.png](./SeekerOfRuin.png)

# Writeup

After trying a bit of steganography, We reverse googled the image and got this interesting reddit post refering to TunicGame

![revgoogle](image.png)

Googling TunicGame and we see a game with the same method of writing:

![tunicgame](image-1.png)

Then we find a [Tunic Writer](https://mitchellwarr.github.io/tunic-writer/) which allows us to recreate the image we have.

![recreated tunic](image-2.png)

Then we get the text `AYM KAPCHIR THEH FLAG FAHKS WITH GREEN TOONIK` and the task tells us to write what we see, but that does not work. After a while someone on my team figures out that we should write what it sounds like and he figures out the flag is actually `I'm capture the flag fox with green tunic`. 