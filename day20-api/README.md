# Day 20 - REST APIs and JSON

## API Used
https://api.github.com/users/octocat

## Equivalent curl Command

curl -s https://api.github.com/users/octocat | python3 -m json.tool

## Python Script
github_api.py

## Fields Extracted
1. Username
2. Name
3. Company
4. Public repositories
5. Followers

## Libraries Used
- requests
- json (built into Python)
