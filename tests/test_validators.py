from lgpd_scan.validators import cpf_validator

def test_valid_cpf_without_mask():
    assert cpf_validator("52998224725") is True

def test_valid_cpf_with_mask():
    assert cpf_validator("529.982.247-25") is True

def test_cpf_wrong_digit():
    assert cpf_validator("529.982.247-26") is False

def test_cpf_equal_digits():
    assert cpf_validator("111.111.111-11") is False

def test_incomplete_cpf():
    assert cpf_validator("529.982.247") is False

def test_valid_cpf_first_digit_zero():
    assert cpf_validator("089.197.906-98") is True

def test_empty_input():
    assert cpf_validator("") is False

def test_invalid_input_letters():
    assert cpf_validator("AAA.AAA.AAA-AA") is False
