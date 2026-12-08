with open("demo.txt","r") as file:
  content=file.read()

vowel="aeiouAEIOU"
vowel_count=0

for char in content:
    if char in vowel:
      vowel_count += 1
print(f"Total number of vowels :{vowel_count}")

