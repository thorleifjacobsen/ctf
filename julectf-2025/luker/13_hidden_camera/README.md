# Hidden camera

Et billig, skjult overvåkningskamera følger med på Cyber og reinsdyrene. Klarer du å få tilgang til strømmen og finne flagget som skjuler seg i signalet?

http://129.241.150.69/

# Writeup

Looking at the source code I found `login.js` which had the following backdoor:

```javascript
g_oWebSession.setItem("userInfo", m_szUserPwdValue);
if($("#UserName").val() == "super_yg") {
    jumpPage();
    return ;
}
```

Using this I was able to get the the GUI.

![Backdoor in GUI](assets/gui-backdoor.png)

Looking at the video window there is a embed which tries to load `rtsp://129.241.150.69:8554/profile0`. Using VLC this prompts me for a username and password, the username did not work without a password.

Going into the Configuration I see a request for a userlist. And behold the following response for that request:

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<UserList version="1.0"
	xmlns="urn:psialliance-org">
	<max_user>10</max_user>
	<User version="1.0" xmlns="urn:psialliance-org">
		<id>1</id>
		<userName>admin</userName>
		<password>a_long_password</password>
		<userType>admin</userType>
	</User>
	<User version="1.0" xmlns="urn:psialliance-org">
		<id>2</id>
		<userName>of</userName>
		<password>oferkul</password>
		<userType>operator</userType>
	</User>
	<User version="1.0" xmlns="urn:psialliance-org">
		<id>3</id>
		<userName>kiwi</userName>
		<password>kiwierkul</password>
		<userType>operator</userType>
	</User>
	<User version="1.0" xmlns="urn:psialliance-org">
		<id>4</id>
		<userName>jhonny</userName>
		<password>jonnyerkul</password>
		<userType>operator</userType>
	</User>
</UserList>
```

Then I could open the stream in VLC using `admin:a_long_password` and see the video. At the moment I checked the stream someone was controlling it using the PTZ controls, so I just piggybacked on that. All the sudden a cup with a false flag appeared the moment i was watching but the team was quick to cover it up. 

![False flag cup](assets/false-flag-cup.png)

![PTZ controls](assets/ptz-controls.png)

![Userlist response](assets/userlist-response.png)

![VLC stream](assets/vlc-stream.png)

![Final flag](assets/final-flag.png)

After watching a drunk driver controlling a camera a while he finally found the last bit of the flag.

# Flag

```
JUL{ho_ho_ho_er_det_jul_snart???}
```