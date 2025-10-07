#!/usr/bin/env python3
import hashlib

target = "3848d1674b648f1d358ec7d68e1a8e764f11c027"
with open("wordlist.txt", "r", errors="ignore") as f:
    for line in f:
        pw = line.strip()
        if not pw: continue
        if hashlib.sha1(pw.encode()).hexdigest() == target:
            print("FOUND:", pw)
            break
    else:
        print("Not found in wordlist.")
