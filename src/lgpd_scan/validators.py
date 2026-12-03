#validate cpf
def cpf_validator(cpf):
    #clean cpf if it has any dots
    cpf_digits = "".join(c for c in cpf if c.isdigit())

    if len(set(cpf_digits)) == 1 or len(str(cpf_digits))!=11:
        return False

    first_digit = calculate_digit(cpf_digits,10)
    second_digit = calculate_digit(cpf_digits,11)

    verification_digits = str(first_digit) + str(second_digit)
    cpf_last2_digits = str((cpf_digits))[-2:]

    if cpf_last2_digits == verification_digits:
        return True
    else:
        return False

def calculate_digit(digits,weigth):
    #calculate verificator digit
    digits_sum = 0
    d = 0
    for i in range(weigth,1,-1):
        digits_sum += int((digits)[d]) * i
        d+=1
    rest = digits_sum%11
    if rest == 0 or rest == 1:
        verificator_digit = 0
    elif rest > 1 and rest <= 10:
        verificator_digit = 11 - rest
    return verificator_digit
