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

# Bandit8-9

goal: The password for the next level is stored in the file data.txt and is the only line of text that occurs only once
commands: sort data.txt | uniq -u
what i lernd: alout coomands first time to see and new mecances

# Bandit9-10

goal:The password for the next level is stored in the file data.txt in one of the few human-readable strings, preceded by several ‘=’ characters.

commands: strings data.txt | grep "="
what i lernd: about | and strengs 






