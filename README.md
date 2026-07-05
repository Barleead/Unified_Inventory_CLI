# Deliverables

1. Main.py (See file in Explorer)
2. README.md (This document)
   - How to run each CLI Command
   - Schema Field mapping notes
   - Which 3 challenges completed

3. Terminal Output (included in README.md)

## How to run each command

I am using VS Code, to run each command use the termical window of VSCode and enter the following commands seperately:

python main.py pull --source all

python main.py list --source netbox

python main.py search --query "Windows" --source all

python main.py stats --source all

## Mapping

### Netbox Mapping

- id -> asset_id
- device_name -> hostname
- primary_ip -> ip_address
- platform -> os
- environment -> environment
- tenant -> owner_context

### Qualys Mapping

- hostname -> hostname
- ip_address -> ip_address
- operating_system -> os
- asset_group -> environment

### CrowdStrike Mapping

- sensor_id -> asset_id
- hostname -> hostname
- local_ip -> ip_address
- os_version -> os
- logged_in_user -> owner_context

## Challenges

Challenge D — Find by IP

used original ip but also tested with one from previous output.

python main.py find-ip --ip 10.0.0.5

Results:

$ python main.py find-ip --ip 10.0.0.5

Results: 0

$ python main.py find-ip --ip 51.160.209.219

Results: 1

[netbox] switch-517 ip=51.160.209.219 so=Windows env=prod owner=Finance

## Terminal Output

### Pull all

$ python main.py pull --source all

Pulled inventory.
Stats: {'total': 1343, 'netbox': 408, 'qualys': 384, 'crowdstrike': 551}

### One source

(I used ". . ." to indicate missing middle entries)

$ python main.py list --source netbox

[netbox] web-752 ip=147.149.196.21 so=Windows env=dev owner=HR
[netbox] web-384 ip=155.197.203.49 so=JunOS env=dev owner=HR
[netbox] switch-784 ip=233.238.123.225 so=IOS env=staging owner=Security
[netbox] db-330 ip=105.102.135.18 so=IOS env=staging owner=Engineering
[netbox] fw-31 ip=199.252.246.156 so=Linux env=staging owner=Engineering
[netbox] web-44 ip=196.4.141.238 so=IOS env=prod owner=Security
[netbox] fw-782 ip=108.34.31.144 so=Windows env=dev owner=Engineering
[netbox] fw-413 ip=204.117.25.44 so=IOS env=dev owner=HR
[netbox] switch-517 ip=51.160.209.219 so=Windows env=prod owner=Finance
[netbox] fw-373 ip=54.26.159.83 so=JunOS env=staging owner=HR
[netbox] web-773 ip=233.24.84.217 so=Linux env=dev owner=HR

. . .

[netbox] switch-607 ip=79.202.36.168 so=IOS env=prod owner=Security
[netbox] web-45 ip=113.73.160.59 so=Linux env=staging owner=Engineering
[netbox] db-409 ip=207.209.120.32 so=IOS env=dev owner=HR
[netbox] db-142 ip=62.29.29.42 so=Windows env=staging owner=Finance
[netbox] fw-592 ip=18.164.228.232 so=JunOS env=prod owner=Engineering
[netbox] db-991 ip=229.50.66.88 so=Windows env=staging owner=Finance
[netbox] web-960 ip=113.6.235.214 so=JunOS env=staging owner=Finance
[netbox] web-696 ip=183.187.223.104 so=Windows env=prod owner=Finance
[netbox] web-507 ip=1.159.153.204 so=IOS env=staging owner=Security

### Search across all

(I again used ". . ." to indicate the missing middle entries)

$ python main.py search --query "Windows" --source all

Results: 572

[netbox] web-752 ip=147.149.196.21 so=Windows env=dev owner=HR
[netbox] fw-782 ip=108.34.31.144 so=Windows env=dev owner=Engineering
[netbox] switch-517 ip=51.160.209.219 so=Windows env=prod owner=Finance

. . .

[netbox] switch-27 ip=214.113.20.241 so=Windows env=prod owner=Finance
[netbox] db-489 ip=57.64.245.140 so=Windows env=staging owner=HR
[netbox] web-157 ip=209.227.115.84 so=Windows env=staging owner=Security
[netbox] fw-942 ip=170.60.194.194 so=Windows env=staging owner=Finance

### Stats

$ python main.py pull --source all

Pulled inventory. Stats: {'total': 1343, 'netbox': 408, 'qualys': 384, 'crowdstrike': 551}
