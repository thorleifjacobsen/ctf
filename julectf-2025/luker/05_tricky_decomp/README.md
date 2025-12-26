# Tricky Decomp

My decompiler isn't super helpful with this program...

[⬇️ tricky_decomp](./tricky_decomp)

# Writeup

File shows its a ELF file, strings shows some interesting facts, looks like it checks if i enter a correct flag. So it must check against something.

```bash
$ strings tricky_decomp
Welcome to my flag checker!
Please enter the flag to verify:
Correct!
Incorrect!
&UDZX=
```

Loading up [dogbolt](https://www.dogbolt.org/) to analyze the binary.

![dogbolt](./assets/dogbolt.png)

Feeling happy with binaryninja, here cleaned a bit up

```c
void sub_8048060() {
    sub_8048235(); /* no return */
}

void sub_8048235() {
    syscall(sys_write {4}, 1, "Welcome to my flag checker!\nPlease enter the flag to verify: ", 0x3e);
    0x804934c(); /* dont really know yet */
    int32_t eax = syscall(sys_read {3}, 0, &data_8049380, 0x64); /* Seems to read input into data_8049380 */

    if (eax == 0x21) /* Lengt check? 33 characters long? */
        *(eax + 0x804937f) = 0;

    /* If any of these checks fail, print incorrect */
    if (eax != 0x21 || 0x4a != data_8049380 || 0x55 != data_8049381 || 0x4c != data_8049382
            || 0x7b != data_8049383 || 0x7d != *(eax + 0x804937e) || 0x6c != data_804938b
            || 0x5f != data_8049392 || 0x65 != data_8049394 || 0x74 != data_8049391
            || 0x5f != data_8049386 || 0x75 != data_8049388 || 0x69 != data_8049384
            || 0x79 != data_804938c || 0x65 != data_804938a || 0x74 != data_8049385
            || 0x69 != data_8049398 || 0x79 != data_804939e || 0x62 != data_8049393
            || 0x73 != data_8049387 || 0x73 != data_804939d || 0x73 != data_8049399
            || 0x5f != data_804938d || 0x65 != data_804939b || 0x6e != data_8049390
            || 0x63 != data_804938e || 0x72 != data_8049389 || 0x61 != data_804939c
            || 0x74 != data_8049396 || 0x61 != data_804938f || 0x5f != data_804939a
            || 0x5f != data_8049395 || 0x68 != data_8049397)
        syscall(sys_write {4}, 1, "Incorrect!\n", 0xc);
    else
        syscall(sys_write {4}, 1, "Correct!\n", 0xa);

    syscall(sys_exit {1}, 0);
}
```

The big `if` verifies the input length, then checks that the string starts with "JUL{" and ends with "}". After that, it validates each character of the flag in a shuffled order to hide the real layout. 

To recover the correct order, we sort the checks by the memory offsets they reference in the input buffer (data_8049380 upward).

My lazy ass got ChatGPT to do that and translating the hex values to ASCII to give me the flag:

```
JUL{it_surely_cant_be_this_easy}
```

But, wait, this fails! This is a red herring! Then a collegue mentioned that it might be self modifying code, so the `0x804934c()` call is suspect. Checking the file with `ldd` shows its not a dynamic executable, so the addresses are static.

```bash
$ ldd tricky_decomp
	not a dynamic executable
```

So the addresses are permanent, so from here i use `objdump -d tricky_decomp` to find the address where it runs the possible self modifying code.

```c
tricky_decomp:     file format elf32-i386

Disassembly of section .text:

08048060 <.text>:
 // This is the main function we saw in the dogbolt disassembly
 8048060:	e8 d0 01 00 00       	call   0x8048235 
 // From here it starts checking the flag within the curly braces
 8048065:	0f b6 4e 0b          	movzbl 0xb(%esi),%ecx 

// Lets jump to the address for the call instruction

 // This is the start of the flag format checking function
 8048235:	5e                   	pop    %esi 
 8048236:	83 c6 05             	add    $0x5,%esi
 8048239:	b8 04 00 00 00       	mov    $0x4,%eax
 804823e:	bb 01 00 00 00       	mov    $0x1,%ebx
 8048243:	b9 f8 92 04 08       	mov    $0x80492f8,%ecx
 8048248:	ba 3e 00 00 00       	mov    $0x3e,%edx
 804824d:	cd 80                	int    $0x80
 // This is the function I did not know what did, which most likely modifies the code
 804824f:	e8 f8 10 00 00       	call   0x804934c 
 // We should break here and dissasemble to see if the code has changed
 8048254:	b8 03 00 00 00       	mov    $0x3,%eax 
```

[Full dump here](./assets/objdump.txt)

So I have the addresses I care for now:

- 0x8048254 - After the unknown function runs
- 0x8048060 - Start of the program
- 0x80482f6 - End of the program

I load it up in gdb

```shell
$ gdb tricky_decomp
(gdb) break *0x8048254
Breakpoint 1 at 0x8048254
(gdb) run
Starting program: /home/hackertoffe/tricky
Welcome to my flag checker!
Please enter the flag to verify:
Breakpoint 1, 0x08048254 in ?? ()
(gdb) disassemble 0x8048060, 0x80482f6
Dump of assembler code from 0x8048060 to 0x80482f6:
   0x08048060:	call   0x8048235
   0x08048065:	movzbl 0xb(%esi),%ecx
   0x08048069:	mov    $0x62,%edi
   0x0804806e:	cmp    %ecx,%edi
   0x08048070:	jne    0x80482d9
   0x08048076:	movzbl 0x12(%esi),%ecx
   0x0804807a:	mov    $0x31,%edi
   0x0804807f:	cmp    %ecx,%edi
   0x08048081:	jne    0x80482d9
   # removed for brevity
   0x080482f4:	xor    %ebx,%ebx
End of assembler dump.
```

[Full dump here](./assets/gdb_dump.txt)

We clearly see the first to characters are changed from 0x6c (l) and 0x5f (\_) to 0x62 (b) and 0x31 (1). Using this now modified dump I can extract the full flag by following the same process as before, either manually sort and order or using ChatGPT again to help me:

# Flag

```
JUL{g00d_j0b_h0pe_1_f00l3d_y0u!}
```

# Sidequest 0x804934c()

What is the assembly code doing at 0x804934c?

```bash
(gdb) disassemble 0x804934c, 0x804A34c
Dump of assembler code from 0x804934c to 0x804a34c:
   0x0804934c:	mov    %ecx,%ebx
   0x0804934e:	add    %edx,%ebx
   0x08049350:	add    $0x2d,%ebx
   0x08049353:	mov    $0x1b,%ecx
   0x08049358:	mov    (%ebx),%al
   0x0804935a:	xor    %al,(%esi)
   0x0804935c:	add    $0x11,%esi
   0x0804935f:	inc    %ebx
   0x08049360:	loop   0x8049358
   0x08049362:	ret
```

### Step 1

`mov   %ecx,%ebx` - In our objdump at 0x8048243 we can see that it moves `0x80492f8` into ecx, so now ebx = 0x80492f8

### Step 2

`add    %edx,%ebx` - In our objdump at 0x8048248 we can see that it moves `0x3e` into edx, so now ebx = 0x80492f8 + 0x3e = 0x8049336

### Step 3

`add    $0x2d,%ebx` - Now ebx = 0x8049336 + 0x2d = 0x8049363

### Step 4

`mov    $0x1b,%ecx` - Sets ecx to 27, which is the length of the inner part of the flag, guessing this is a loop counter?

### Step 5

`mov    (%ebx),%al` - Moves one byte at address 0x8049363 into al register. Al is the lower 8 bits of eax register.

### Step 6

`xor    %al,(%esi)` - Xors the byte in al with the byte at address ESI. ESI is set at 0x8048065 with a `pop esi` instruction, pop gets the last value from the stack, which is the return address from the call instruction at 0x8048060, so ESI = 0x8048065. Then at 0x8048236 it adds 5 to ESI, so ESI = 0x804806A, which points directly to the hardcoded character inside the first mov instruction that is used for the flag comparison.

This is where it is modifying the code in realtime. As we see the 0x8048070 is 6c (l) in the original dump, but after the xor it becomes 62 (b) as we saw in gdb.

```bash
 8048060:	e8 d0 01 00 00       	call   0x8048235
 8048065:	0f b6 4e 0b          	movzbl 0xb(%esi),%ecx
 8048069:	bf 6c 00 00 00       	mov    $0x6c,%edi
               ^^
               0x804806A
```

### Step 7

`add    $0x11,%esi` - Increases esi by 0x11 (17 in decimal). So the next byte to xor is 17 bytes further in the user input. Lets verify

```bash
 8048069:	bf 6c 00 00 00       	mov    $0x6c,%edi
 804806e:	39 cf                	cmp    %ecx,%edi
 8048070:	0f 85 63 02 00 00    	jne    0x80482d9
 8048076:	0f b6 4e 12          	movzbl 0x12(%esi),%ecx
 804807a:	bf 5f 00 00 00       	mov    $0x5f,%edi
 804807f:	39 cf                	cmp    %ecx,%edi
 8048081:	0f 85 52 02 00 00    	jne    0x80482d9
```

Counting 17 bytes after 6C ends us on 5F which is the second checked character, so this matches perfectly.

### Step 8

`inc    %ebx` - Increases ebx by 1, so the next byte to read from the data section is the next byte.

### Step 9

`loop   0x8049358` - Decreases ecx by 1, and jumps to 0x8049358 (Step 5) if ecx != 0. 
Basically a small loop to repeat the xor process for 27 bytes.

## Conclusion

This function xors all compared bytes with a key stored in the data section starting at address 0x8049363. Lets extract the key bytes using `objdump -s tricky_decomp`

![alt text](./assets/objdump-data.png)

This is our secret key: `0e6e032b6f2a0e2655445a583d170617371c0b5318514411006f04`

Let me by checking the original first two checks `0x6c` and `0x5f`

```
0x6c XOR 0x0e = 0x62 (b)
0x5f XOR 0x6e = 0x31 (1)
```

This perfectly matches the modified bytes we saw in gdb.

The end.. whoever reads here congratulations! a prince will contact you about a money transfer of $1,000,000 USD soon⸮