# sloth

Some files were stored on an old usb-stick, but this was unforunately formatted. If there just was some way to find and retrieve these files, it could be possible to find a flag...

[⬇️ disk.zip](./disk.zip)

# Writeup

This took a while, We tried binwalk and everything. As it is a deleted disk we started doing recovery instead, found [Testdisk](https://www.cgsecurity.org/wiki/TestDisk_Download)

Using this we could run `testdisk_static disk.raw`, select `Intel` as partition table type. Selected `Analyze` then enter a few times until it does a Deep Analyze.

![Analyze](image-1.png)

It shows two partitions now, on the first one one and pressing `P` to list files, we see a file named `Nothing to see here, move along`. We can copy this file to our local machine and read it. (Using shortcut C for copy). 

`...and now for something completely different!`

Then on the Linux partition we see 2aa, 2ab, 2ac and 2ad.

![linux](image-2.png)

Copying them and concatting them into a single file `2all` and then running binwalk on it, we see that it has a file `0` in it.

```bash
$ cat 2aa > 2all
$ cat 2ab >> 2all
$ cat 2ac >> 2all
$ cat 2ad >> 2all
$ binwalk -e --dd '.*' 2all
DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
0             0x0             xz compressed data
```

Running binwalk on this 0 file 

```bash
$ cd _2all.extracted/
$ binwalk -e --dd '.*' 0

DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
0             0x0             POSIX tar archive, owner user name: "z"
```

I finally got some valid data. Stuppul.gpx and Hegra.kmz.

```bash
$ ls -lah
total 1.7M
drwxr-xr-x 2 toffe toffe 4.0K Oct  7 22:07 .
drwxr-xr-x 3 toffe toffe 4.0K Oct  7 22:07 ..
-rw-r--r-- 1 toffe toffe 859K Oct  7 22:07 0.tar
-rw-r--r-- 1 toffe toffe 852K Aug 14 10:38 Hegra.kmz
-rw-r--r-- 1 toffe toffe 4.1K Aug 14 10:35 stuppul.gpx
```

Inside stupull.gpx we see the SiktCTF{} and a bunch of coordinates. Finding a website showing GPX coordinates we see that it is a track of the word `track`. 

![Alt text](image.png)

Flag is `SiktCTF{track}`