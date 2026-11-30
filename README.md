Project Overview
For this assignment, I worked on ten different examples of security vulnerabilities. The goal was to understand what was wrong with each code examples and find a better and more secure way to fix it.

1.- Broken Access Control-JavaScript
The problem with this code was the users could access someone else profile. I fixed it by checking if the user is logged in and if the profile belongs to them. This helps protect other users personal information.

2.- Broken Access Control-Python
This example had a similar problem. I added a login requirement and checked the users ID before giving access to the account. This prevents users from accessing accounts that do not belong to them.

3.- Cryptographic Failures-Java
The original code used MD5, which is not secure enough for storing passwords. I replaced it with PBKDF2, added a random salt, and used 600,00 iterations. This makes stolen password hashes harder to crack.

4.- Cryptographic Failures-Python
This example used SHA-1, which is also not recommended for password storage. I changed it to PBKDF2-SHA256 with a random salt and 600,000 iterations to provide better password protection.

5.-SQL Injection-Java
The original code allowed user input to become part of the SQL query. Someone could use this to access private database information. I fixed it by using Prepared Statement, which separates the users input from the SQL instructions.

6.- NoSQL Injection-JavaScript
The problem was the code accepted user input without checking it. I added input validation to make sure the username contains only allowed characters. This helps prevent someone from manipulating the database query.

7.-Insecure Design-Password Reset
The original code allowed someone to change a password just by knowing the users email. I added a security token that expires after 15 minutes and can only be used once. I also added password hashing. The token needs to be sent securely to the account owner to prevent account takeover.

8.- Software and Data Integrity Failures
The original code downloaded and external script without checking if it had been modified. I added and integrity hash so the browser can verify the file and block it if someone has changed it.

9.- Server-Side Request Forgery (SSRF)
The problem was that users could enter any URL, which could give them access to private systems. I created a list of approved websites, disabled redirects, and added a timeout. This gives the application more control over where request are sent. 

10.- Identification and Authentication Failures.
The original code compared passwords directly, which could put users passwords at risk if the database was stolen. I used PBKDF2 to hash the password and compare it with the stored hash instead of using plaintext passwords. 

Conclusion
What I learned from this assignment is how small mistakes in our code can become big security problems. I also learned different ways to protect passwords, validate user input, and control access to information. I believe this will help me become a better software developer and understand the importance of security when creating applications.