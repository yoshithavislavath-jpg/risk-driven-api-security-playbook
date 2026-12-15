02-Code
=======

This project is a security assessment against OWASP crAPI (a pre-built, deliberately
vulnerable test application), not an original piece of software, so there is no large
codebase to submit here. Most of the technical work was carried out directly with
existing security tools: Burp Suite (Repeater and Decoder) and Chrome DevTools to
intercept, replay and inspect requests, and JWT Tool to inspect and attack JSON Web
Tokens. That evidence (requests, responses and screenshots) is in 03-Result.

The one piece of original code produced for this milestone is the script below, used
in TC02 (JWT Validation Weakness) to forge a manipulated token.

Files in this folder:

- tc02_forge_jwt.py
  A short PyJWT script that takes a captured, valid JWT (token.txt), decodes it
  without verifying its signature, changes the subject claim to another user's
  account, and re-signs the token as HS256 using a candidate secret. The forged
  token is saved to tc02_forged_hs256.txt and was then replayed against the
  Identity dashboard endpoint in Burp Repeater (see TC02 in Section 6 of the
  report, and the corresponding evidence in 03-Result).

- jwt_tool_commands.txt
  The JWT Tool commands used alongside the script: inspecting the captured
  token's structure, then running JWT Tool's secret-cracking mode against it
  with a common-secrets wordlist to test whether the signing secret was
  guessable.

Together, these two things (the script and the JWT Tool commands) cover the TC02
token-manipulation step described in the report; the other two confirmed findings,
TC01 and TC04, were carried out entirely through Burp Suite Repeater and Chrome
DevTools without any custom scripting, since they only required editing a VIN or an
Authorization header rather than constructing a new token.
