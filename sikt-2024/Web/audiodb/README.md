# audiodb

My little brother made a new audio database and player site. Hope its secure...

http://challenges.ctf.sikt.no:5006/

# Writeup

The site is a simple audio player with a list of songs. The only thing that stands out is the `audio` folder where the files are. Opening that it seems to have indexing enabled and we can see all the files.

![alt text](image.png)

Started decoding manually the 4-5 beeps and saw `SiktC` slowly emerging. Finally we found a website where we could upload and decode the morse code. 

https://morsecode.world/international/decoder/audio-decoder-expert.html

The message was `SIKTCTF HELPIMSTUCKINTHEPLAYLIST`

According to the rules 

1. The flag format follows this regex pattern: /^SiktCTF{.*}$/.
2. Here's an example of a valid flag: SiktCTF{th1s_i5_4_fl4g’+!-.@#$%?}. Any flag not in this format is considered invalid.

We tried adding `SiktCTF{}` to the message and got the flag `SiktCTF{HELPIMSTUCKINTHEPLAYLIST}` but that failed. Tried it raw as we got it and that was correct. Sikt, follow your own rules!! :) 
