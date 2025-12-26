# Santa's Workshop (Bonus)

Wow! That vulnerability was quite an oversight, we'll fix it ASAP. Luckily our most vaulable posessions are on an isolated server. When developing the backend we were almost certain that no-one other than the toy-makers and Santa himself could inspect the presents, but after seeing your hacking abilities we're not so sure anymore... Note: same instance and handout as for Santa's Workshop.

# Writeup

Seems like the present server takes a `present` and `roles` post parameter to view a present. Trying to access some presents without the right role gives me an error:

```js
app.post("/present/info", (req, res) => {
    const { presentname, roles } = req.body;

    if (!roles.includes("santa") && !roles.includes("toy-maker")) {
        return res.status(403).send("Access denied");
    }
```

The role seems to be fetched by the frontend server from the database. And I found no way of overwriting. I was looking at 

- SSRF
- Prototype Pollution
- SQL Injection


```sql
---- server start ----
[DB] CREATE TABLE IF NOT EXISTS elf ( id VARCHAR(11) PRIMARY KEY, username TEXT UNIQUE NOT NULL, password TEXT NOT NULL, verified INTEGER DEFAULT 0 );
[DB] CREATE TABLE IF NOT EXISTS roles ( id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT UNIQUE NOT NULL );
[DB] CREATE TABLE IF NOT EXISTS elf_roles ( elf_id VARCHAR(11) NOT NULL, role_id INTEGER NOT NULL, PRIMARY KEY (elf_id, role_id), FOREIGN KEY (elf_id) REFERENCES elf(id) ON DELETE CASCADE, FOREIGN KEY (role_id) REFERENCES roles(id) ON DELETE CASCADE );
[DB] INSERT OR IGNORE INTO roles (name) VALUES ('elf');
[DB] INSERT OR IGNORE INTO roles (name) VALUES ('intern');
[DB] INSERT OR IGNORE INTO roles (name) VALUES ('toy-maker');
[DB] INSERT OR IGNORE INTO roles (name) VALUES ('reindeer');
[DB] INSERT OR IGNORE INTO roles (name) VALUES ('santa');
Server running on port 8000
---- register ---- 
[DB] INSERT INTO elf (id, username, password, verified) VALUES ('79019315147', 'tester', passwd, 0.0)
[DB] SELECT id FROM roles WHERE name = 'elf'
[DB] INSERT OR IGNORE INTO elf_roles (elf_id, role_id) VALUES ('79019315147', 1.0)
[DB] SELECT id FROM roles WHERE name = 'intern'
[DB] INSERT OR IGNORE INTO elf_roles (elf_id, role_id) VALUES ('79019315147', 2.0)
---- login -----
[DB] SELECT * FROM elf WHERE username = 'tester'
[DB] SELECT r.name FROM roles r JOIN elf_roles er ON r.id = er.role_id WHERE er.elf_id = '79019315147'
[DB] SELECT id, username, verified FROM elf WHERE id = '79019315147'
[DB] SELECT r.name FROM roles r JOIN elf_roles er ON r.id = er.role_id WHERE er.elf_id = '79019315147'
[DB] SELECT id, username, verified FROM elf WHERE id = '79019315147'
[DB] SELECT r.name FROM roles r JOIN elf_roles er ON r.id = er.role_id WHERE er.elf_id = '79019315147'
[DB] SELECT id, username, verified FROM elf WHERE id = '79019315147'
[DB] SELECT r.name FROM roles r JOIN elf_roles er ON r.id = er.role_id WHERE er.elf_id = '79019315147'
---- request present ----
[DB] SELECT id, username, verified FROM elf WHERE id = '79019315147'
[DB] SELECT r.name FROM roles r JOIN elf_roles er ON r.id = er.role_id WHERE er.elf_id = '79019315147'
[DB] SELECT id, username, verified FROM elf WHERE id = '79019315147'
[DB] SELECT r.name FROM roles r JOIN elf_roles er ON r.id = er.role_id WHERE er.elf_id = '79019315147'
``` 

------formdata-undici-076628785014
Content-Disposition: form-data; name="roles"

["elf","intern"]
------formdata-undici-076628785014
Content-Disposition: form-data; name="presentname"

flag
------formdata-undici-076628785014--

## Update: 25th December 2025

Solution has been released, i was on the right track with form-data manipulation. The server uses `undici` to parse form-data, and it seems like it has something about predictable randomness. Dang I was so close!! 


# Flag

```
flag{daaang_it_1_w4s_s0_cl0s3_y3t_s0_f4r!}
```
