# T1 - CTF / Pentesting

## 1. Obedient Cat
I learned how to work with files using the command line and read the contents of a file. This challenge helped me understand basic Linux file-handling commands.
<img width="986" height="517" alt="image" src="https://github.com/user-attachments/assets/88e5d251-7943-45b8-be32-cf316d5cc8e1" />

## 2. Wave a Flag
I learned how to use help options to explore a program and understand how it works. This helped me become more familiar with command-line tools.
<img width="728" height="510" alt="image" src="https://github.com/user-attachments/assets/2cce6b70-a989-4e9f-bc15-13a34e0812fb" />

## 3. Nice netcat
I learned how to use Netcat (nc) to connect to a remote server using a hostname and port. I also learned how to decode numeric values into readable characters using ASCII 
<img width="722" height="515" alt="image" src="https://github.com/user-attachments/assets/3616d326-6a4d-442d-8fea-5a7e6d183e07" />
ok i did ahuge mistake i thought that i have to solve this<img width="1233" height="551" alt="image" src="https://github.com/user-attachments/assets/17bac6e5-f62a-4b78-b45c-6852a47cca90" />
i think its a goog thing thou anaway it was super hard(theat i solved bay mistake that you sent its was super ez) i toke a day


# T3 – Blue Team: Investigate a Server Log

## Q1. How many failed logins are there in total?

There are **17 failed login attempts** in total.

Command:
```bash
grep "Failed" ~/auth.log | wc -l
```

## Q2. Which IP address failed the most times?

The IP address **185.220.101.7** failed the most times, with **8 attempts**.

Command:
```bash
grep "Failed" ~/auth.log | grep -o "from [0-9.]*" | sort | uniq -c
```

## Q3. Which usernames did the attackers try?

The attackers tried these usernames:

- root
- admin
- test
- oracle
- ubuntu
- pi
- deploy

Command:
```bash
grep "Failed" ~/auth.log
```

I reviewed the failed login entries and identified the different usernames manually.

## Q4. Did any attacker get in? Which IP, at what time, and what did they do right after? If you were the defender, what would you do first?

Yes, an attacker successfully logged in using the `deploy` account.

- IP address: 45.142.120.9
- Time: December 14, 04:40:31
- Username: deploy

Right after logging in, the attacker used `sudo` to run a command that attempted to read the `/etc/shadow` file.

Commands:
```bash
grep "Accepted password" ~/auth.log
grep "sudo: deploy" ~/auth.log
```

As a defender, I would first isolate the affected server from the network while preserving logs and evidence for investigation.


# T4 – Digital Forensics: Secrets in Images

### Challenge 1: information
I learned how digital images can contain hidden metadata that is not visible when opening them normally. I used ExifTool to inspect image information and discovered that metadata can contain unexpected encoded data.
<img width="1158" height="537" alt="image" src="https://github.com/user-attachments/assets/12c9e728-5dc8-45c8-b77c-a2cb226fa083" />

### Challenge 2: Glory of the Garden
I learned that image files may contain hidden information beyond their visible content. This challenge helped me understand how digital forensic tools can reveal information that is not immediately noticeable.
<img width="1140" height="510" alt="image" src="https://github.com/user-attachments/assets/0c7dfbfb-2519-40a5-a2f7-f137f6834ba3" />

### Personal Reflection
I genuinely enjoyed T4 and its field, Digital Forensics. I found the idea of discovering hidden information inside ordinary images interesting, and it made me more curious about this area. However, I enjoyed T7 much more.

### Optional Task
I would like to discuss the optional task included in this assignment with the instructor individually, as I have some specific points I would like to talk about regarding it.


# T5 – Crypto: Decode Our Message

## Decoded Message

Small steps every day beat one big weekend. Keep going, Nibras.

## Layers Used

1. ROT13 (Caesar Cipher with a shift of 13 letters).
2. Base64 Encoding.

The message was decoded by reversing the layers: Base64 first, then ROT13.

## Terminal Commands

First, I decoded the Base64 layer:

```bash
echo 'RnpueXkgZmdjcmYgcmlyZWwgcW5sIG9ybmcgYmFyIG92dCBqcnJ4cmFxLiBYcnJjIHRidmF0LCBBdm9lbmYu' | base64 -d
```

Then, I decoded the ROT13 layer:

```bash
echo 'Fznyy fgcrf rirel qnl orng bar ovt jrrxraq. Xrrc tbvat, Avoenf.' | tr 'A-Za-z' 'N-ZA-Mn-za-m'
```

## Bonus: Encoding vs Encryption

Encoding changes the representation of data so it can be stored or transmitted easily, while encryption protects data confidentiality using a key.

# T6 – Cloud / DevSecOps: Run It, Then Scan It

## 1. Old Nginx Version

- Image: `nginx:1.14`
- Operating System: Debian 9.8
- CRITICAL vulnerabilities: **31**

## 2. New Nginx Version

- Image: `nginx:latest`
- Operating System: Debian 13.8
- CRITICAL vulnerabilities: **1**

## 3. Old Version CVE

- CVE: `CVE-2017-8872`
- Library: `libxml2`
- Vulnerability: Out-of-bounds Read in `htmlParseTryOrFinish`.

This vulnerability can cause a denial of service or information disclosure when processing certain HTML input.

Reference: https://access.redhat.com/security/cve/cve-2017-8872

## 4. Why Updating Matters

Updating software helps reduce known security vulnerabilities, improve security, and protect systems from potential attacks.

## 5. Conclusion

The scan showed a significant reduction in critical vulnerabilities, from 31 in the old Nginx image to 1 in the latest image.


### T7 – OSINT: What Does Your GitHub Leak?

I had already changed my Git email to my GitHub noreply address before completing this task. After checking my GitHub settings, my personal email is no longer exposed in my new activity.

I learned that older commits may still show the original email because their author information is stored when they are created.

I have been interested in OSINT and digital information gathering for a long time. I genuinely enjoy investigating publicly available information, discovering hidden details, and understanding what digital footprints can reveal about a person. This task was especially interesting to me because it gave me a chance to explore this field myself.
