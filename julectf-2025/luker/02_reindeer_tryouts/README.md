# Reindeer Tryouts

Can you submit your favourite Rudolph picture to Santa's Reindeer Tryouts, and obtain `/flag.txt` on the server?

> Merk at instanceren kan være litt treig og buggy. Det kan være at du må vente fra lenken kommer opp til serveren kjører (typisk Bad Gateway-error), eller at du må restarte instansen (typisk SSL-error)

# Writeup

Was greeted by a seasonal appropriate website:

![Website](./assets/website.png)

Allowed me to uplaod files, I quickly saw the uplaod was .php and knew I was most likely dealing with a PHP server and could try to upload a webshell.

Uploading a simple webshell shows the file uploaded succesfully:

![Webshell uploaded](./assets/upload-php.png)

Visiting the webshell gives me a PHP error confirming that it runs:

![Webshell error](./assets/php-verified.png)

Then just using the webshell to read the flag file:

![Flag read](./assets/flag.png)

# Flag

```
JUL{b3_4w4re_0f_vuln3r4bl33_f113_upl04ds!}
```