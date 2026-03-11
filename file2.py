
# Comparisions:
#   Equal:            ==
#   Not Equal         !=
#   Greater Than:     >
#   Less Than:        <
#   Greater or Equal: >=
#   Less or Equal:    <=
#   Object Identity:  is
#   and
#   or
#   not

# False Values:
#     False
#     None
#     Zero of any numeeric type
#     Any empty sequence. For example, '',(),[].
#     Any empty mapping. For example, {}.

# condition = {''}

# if condition:
#     print('Evaluated to True')
# else:
#     print('Evaluated to False')


import os


print(os.getcwd())

os.chdir('/Users/HemanMandhania/Desktop')

#os.rmdir('os-demo/Sub-Dir-1')
os.rename('HM-test.txt', 'test.txt')

print(os.listdir())