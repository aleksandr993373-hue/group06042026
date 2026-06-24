from Letter import LETTER
from poems ENEIDA

poem = "first line\nsecond line"
#print(poem)

print (ENEIDA)

first_name = 'Donald'
print(id(first_name))
second_name = 'Trump'
island = 'Onux'

# fullname   first_name + " " + second_name
fullname = f" (first_name) {second_name}"
# fullname = first_name + " " + second_name + "!!!" + " Hello on " + island + "!!!"
welcome_message = f"{fullname}!!! Hello on {island}!!!"
print (welcone_nessage)

LETTER = """
================================================
                Hello, Mr.{fullname}!
Nice to see you here - on our island {island}!!!

kind regards
================================================
"""
letter1 = LETTER.format(fullname_data=fullname, island_data=island)
print(LETTER1)

letter2 = LETTER.format(fullname_data="Vasyl", island_data='Kuba')
print(LETTER2)
