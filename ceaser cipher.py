def encrypt(message, shiftvalue):
  result = ""
  for letter in message:
     if letter == ' ':
        result += letter
     elif letter.isalpha():        #checks if a the letter is an alphabet A-Z/a-z
        if letter.islower:               #if the character is lowercase
            position = ord(letter) - ord('a') #ord() returns the ascii code to determine the original position of the letter
            new_position = (position + shiftvalue) %26 #shifts value within 97-123
            new_char = chr(new_position + 97)
            result += new_char
        elif letter.isupper():
            position = ord(letter) - ord('A')
            new_position = (position + shiftvalue) %26
            new_char = chr(new_position + 97)
            result += new_char
        else:
            result += letter
  print(result)

def decrypt(message, shiftvalue):
   result = ""
   for char in message:
      if char == ' ':
         result += ' '
      elif char.isalpha(): 
         if char.islower():
            position = ord(char) - ord('a')
            new_position = (position - shift) %26
            new_char = chr(new_position + 97)
            result += new_char
         elif char.isupper():
             position = ord(char) - ord('a')
             new_position = (position - shift) %26
             new_char = chr(new_position + 97)
             result += new_char
         else:
            result += char
   print(result)

print('''
   _____                         _____ _       _               
  / ____|                       / ____(_)     | |              
 | |     __ _  ___  ___  __ _  | |     _ _ __ | |__   ___ _ __ 
 | |    / _` |/ _ \/ __|/ _` | | |    | | '_ \| '_ \ / _ \ '__|
 | |___| (_| |  __/\__ \ (_| | | |____| | |_) | | | |  __/ |   
  \_____\__,_|\___||___/\__,_|  \_____|_| .__/|_| |_|\___|_|   
                                       | |                     
                                       |_|                     
''')

print("Welcome to Caeser's Cipher!\n>>> Type encode to encrypt text\n>>> Type decode to decrypt text")
command = input("Enter command: ").lower()
text = input("Enter text: ").lower()
shift = input("Enter shift value: ")
shift = int(shift)
if command == "encode":
    encrypt(text, shift)
elif command == "decode":
   decrypt(text,shift)