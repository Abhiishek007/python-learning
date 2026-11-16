full_dot = '●'
empty_dot = '○'

def create_character(character_name, strength, intelligence, charisma):
    # 1. Name checks
    if not isinstance(character_name, str):
        return "The character name should be a string"
    if character_name == '':
        return "The character should have a name"
    if len(character_name) > 10:
        return "The character name is too long"
    if ' ' in character_name:
        return "The character name should not contain spaces"
        
    # 2. Type checks for stats (using 'or' so if ANY stat is wrong, it triggers)
    if not isinstance(strength, int) or not isinstance(intelligence, int) or not isinstance(charisma, int):
        return "All stats should be integers"
        
    # 3. Value limits check (Min 1)
    if strength < 1 or intelligence < 1 or charisma < 1:
        return "All stats should be no less than 1"
        
    # 4. Value limits check (Max 4)
    if strength > 4 or intelligence > 4 or charisma > 4:
        return "All stats should be no more than 4"
        
    # 5. Total points check (Must equal exactly 7)
    if strength + intelligence + charisma != 7:
        return "The character should start with 7 points"
        
    # 6. Formatting the output string
    return (
        f"{character_name}\n"
        f"STR {full_dot * strength}{empty_dot * (10 - strength)}\n"
        f"INT {full_dot * intelligence}{empty_dot * (10 - intelligence)}\n"
        f"CHA {full_dot * charisma}{empty_dot * (10 - charisma)}"
    )


# eg.
character_1 = create_character('Abhishek',3,3,1)
print(character_1)