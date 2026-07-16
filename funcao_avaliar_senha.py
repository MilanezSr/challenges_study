def padrao_de_senha(password):

    have_number = False 
    
    for number in password:
        if number.isdigit():
            have_number = True

    have_upper = False

    for upper in password:
        if upper.isupper():
            have_upper = True

    have_lower = False

    for lower in password:
        if lower.islower():
            have_lower = True

    have_symbol = False

    for sy in password:
        if sy in "!@#$%&*_-":
            have_symbol = True

    if len(password) >= 14 and have_number and have_upper and have_lower and have_symbol:
        return "high"

    elif len(password) >= 12 and (have_symbol + have_upper + have_lower + have_number) >= 3:
        return "medium"
        
    else: 
        return "low" 

passw = input('Digite a sua senha para teste: ')

result = padrao_de_senha(passw)

print(f'Password force: {result}')
