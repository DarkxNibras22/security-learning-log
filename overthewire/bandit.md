# bandit0-1
goal : its in readme file 

Commands: ls
          cat readme
what i learnd : The cat command can display the contents of a file

-----

# bandit1-2

goal: its in a a file name -
Commands: cat./-
what i learnd : that to open afile names - you need ./ 

# bandit2-3

goal: the password in file name --spaces in this filename--
so you cant open a file has that name 
commands: cat "./--spaces in this filename--"
what i learnd : Spaces in filenames can make commands harder to use, so quotation marks can help

# Bandit 3 → 4

Goal: The password is stored in a hidden file inside the inhere directory.

Commands:
cd inhere
ls -la
cat .hidden

What I learned: Hidden files start with a dot (.) and ls -la displays hidden files.

# Bandit4-5

goal: the password in inhere 
commands: cd inhere
          file ./*
          cat ./-file07
what i learnd : how to use file command     

# Bandit5-6

goal: the password human-readable
1033 bytes in size
not executable
soo
commands:find . -type f -size 1033c
         cat ./maybehere07/.file2    
what i lernd : to use find and to open a hiden file 
# Bandit6-7

goal: the password in owned by user bandit7
owned by group bandit6
33 bytes in size
soo
commands:find / -user bandit7 -group bandit6 -size 33c 2>/dev/null
         cat /var/lib/dpkg/info/bandit7.password
what lernd: more abut find and cat

# Bandit 7 → 8

Goal: The password is stored in data.txt next to the word millionth.

Commands:
grep millionth data.txt

What I learned: grep searches a file for a specific word or text | i solve it under 60s
The password for the next level is stored in the file data.txt, which contains base64 encoded data
# Bandit8-9

goal: The password for the next level is stored in the file data.txt and is the only line of text that occurs only once
commands: sort data.txt | uniq -u
what i lernd: alout coomands first time to see and new mecances

# Bandit9-10

goal:The password for the next level is stored in the file data.txt in one of the few human-readable strings, preceded by several ‘=’ characters.

commands: strings data.txt | grep "="
what i lernd: about | and strengs 

# bandit10-11

 goal: The password for the next level is stored in the file data.txt, which contains base64 encoded data

commands: base64 -d data.txt

what i learned: I learned how to decode Base64-encoded data using the base64 -d command and retrieve the original text

# Bandit 11-12

goal:The password for the next level is stored in the file data.txt, where all lowercase (a-z) and uppercase (A-Z) letters have been rotated by 13 positions

commands: cat data.txt | tr 'A-Za-z' 'N-ZA-Mn-za-m'

what ilearnd: I learned how to decode ROT13 encryption using the Linux tr command by replacing encrypted characters with their original letters

# Bandit 12-13

## Bandit Level 12 → Level 13

### Goal
The password for the next level was stored in `data.txt`, which was a hexdump of a repeatedly compressed file.

### Commands
```bash
mktemp -d
cp ~/data.txt .
mv data.txt data.hex
xxd -r data.hex data

file data

mv data data.gz
gunzip data.gz

file data

mv data data.bz2
bunzip2 data.bz2

file *

tar -xf data
tar -xf data5.bin

mv data6.bin data6.bz2
bunzip2 data6.bz2

tar -xf data6

mv data8.bin data8.gz
gunzip data8.gz

file data8
cat data8
```

### What I learned
I learned how to reverse a hexdump using `xxd -r`, identify file types using `file`, and extract repeatedly compressed files using `gzip`, `bzip2`, and `tar`. I also learned how to use temporary directories to safely work with files without modifying the original data.
i felt like am peeling an onion 

 ## Level 13 → 14

### Commands
- `ls -la`
- `exit`
- `scp`
- `chmod 600`
- `ssh -i`
- `cat`

### What I learned
- How to use an SSH key.
- How to copy files using SCP.
- How to change file permissions.
- How to log in using SSH without a password.
- How to read a file using cat.

## Level 14 → 15

### Commands
- `nc localhost 30000`
- `cat /etc/bandit_pass/bandit14`

### What I learned
- What Netcat (nc) does.
- What localhost means.
- How to connect to a specific port.
- How to send data through a network connection.
- How to receive a response from a server.

