greeting = 'This is py file 1'
name = 'Mr.Pie'
company = 'XYZ'

message = f'{greeting}, {name.upper()}. Welcome!', company

print(message)

print("hello.py file")

print("This is a modified file")

# ---
# -name: Install NMAP
# -become: true
# -hosts: all

# tasks:
# - name: Check NMAP in installed.
# apt:
#   name: NMAP
#   state: present
#   update_cache: true
#   become: true