"""Test ComplexNumber."""

from math import atan, pi

import pytest

from complex_number import ComplexNumber


@pytest.fixture
def z1() -> ComplexNumber:
    return ComplexNumber(0, 0)


@pytest.fixture
def z2() -> ComplexNumber:
    return ComplexNumber(1, 1)


@pytest.fixture
def z3() -> ComplexNumber:
    return ComplexNumber(-1, -1)


@pytest.fixture
def z4() -> ComplexNumber:
    return ComplexNumber(2, 3)


@pytest.fixture
def z5() -> ComplexNumber:
    return ComplexNumber(0, -3)


@pytest.fixture
def z6() -> ComplexNumber:
    return ComplexNumber(0, 2)


@pytest.fixture
def z7() -> ComplexNumber:
    return ComplexNumber(2, -2)


@pytest.fixture
def z8() -> ComplexNumber:
    return ComplexNumber()


def test_init(z1: ComplexNumber, z2: ComplexNumber, z8: ComplexNumber) -> None:
    """Test the __init__ method."""
    assert z1._real == 0
    assert z1._imag == 0
    assert z8._real == 0
    assert z8._imag == 0
    assert z2._real == 1
    assert z2._imag == 1
    with pytest.raises(TypeError):
        ComplexNumber("a", "b")  # ty: ignore[invalid-argument-type]


def test_real_getter(z1: ComplexNumber, z2: ComplexNumber, z3: ComplexNumber) -> None:
    """Test the real property getter."""
    assert z1.real == 0
    assert z2.real == 1
    assert z3.real == -1


def test_real_setter(z1: ComplexNumber) -> None:
    """Test the real property setter."""
    z1.real = 2
    assert z1 == ComplexNumber(2, 0)


def test_imag_getter(z1: ComplexNumber, z2: ComplexNumber, z3: ComplexNumber) -> None:
    """Test the imag property getter."""
    assert z1.imag == 0
    assert z2.imag == 1
    assert z3.imag == -1


def test_imag_setter(z1: ComplexNumber) -> None:
    """Test the imag property setter."""
    z1.imag = 2
    assert z1 == ComplexNumber(0, 2)


def test_modulus_getter(
    z1: ComplexNumber,
    z2: ComplexNumber,
    z3: ComplexNumber,
    z4: ComplexNumber,
) -> None:
    """Test the modulus property getter."""
    assert z1.modulus == 0
    assert z2.modulus == 2**0.5
    assert z3.modulus == 2**0.5
    assert z4.modulus == 13**0.5


def test_modulus_setter(z2: ComplexNumber, z3: ComplexNumber) -> None:
    """Test the modulus property setter."""
    z2.modulus = 5
    assert z2.modulus == pytest.approx(5)
    with pytest.raises(ValueError):
        z3.modulus = -2


def test_argument_getter(
    z1: ComplexNumber,
    z2: ComplexNumber,
    z3: ComplexNumber,
    z4: ComplexNumber,
    z5: ComplexNumber,
    z7: ComplexNumber,
) -> None:
    """Test the argument property getter."""
    with pytest.raises(ValueError):
        _ = z1.argument
    assert z2.argument == pytest.approx(pi / 4)
    assert z3.argument == pytest.approx(1.25 * pi)
    assert z4.argument == pytest.approx(atan(3 / 2))
    assert z5.argument == pytest.approx(1.5 * pi)
    assert z7.argument == pytest.approx(1.75 * pi)


def test_argument_setter(z2: ComplexNumber, z3: ComplexNumber) -> None:
    """Test the argument property setter."""
    z2.argument = pi
    assert z2.argument == pytest.approx(pi)
    z3.argument = pi
    expected = ComplexNumber.from_polar(2**0.5, pi)
    assert z3.real == pytest.approx(expected.real)
    assert z3.imag == pytest.approx(expected.imag)


def test_print(z2: ComplexNumber, capsys: pytest.CaptureFixture[str]) -> None:
    """Test the print method."""
    z2.print()
    assert capsys.readouterr().out == "1.00+1.00i\n"

    z2.print(3)
    assert capsys.readouterr().out == "1.000+1.000i\n"


def test_add(z1: ComplexNumber, z2: ComplexNumber) -> None:
    """Test the __add__ method."""
    assert z1 + z2 == ComplexNumber(1, 1)


def test_iadd(z1: ComplexNumber, z2: ComplexNumber) -> None:
    """Test the __iadd__ method."""
    z1 += z2
    assert z1 == ComplexNumber(1, 1)


def test_sub(z1: ComplexNumber, z2: ComplexNumber) -> None:
    """Test the __sub__ method."""
    assert z1 - z2 == ComplexNumber(-1, -1)


def test_isub(z1: ComplexNumber, z2: ComplexNumber) -> None:
    """Test the __isub__ method."""
    z1 -= z2
    assert z1 == ComplexNumber(-1, -1)


def test_mul(z2: ComplexNumber, z3: ComplexNumber) -> None:
    """Test the __mul__ method."""
    result = z2 * z3
    assert result.real == pytest.approx(0)
    assert result.imag == pytest.approx(-2)


def test_imul(z2: ComplexNumber, z3: ComplexNumber) -> None:
    """Test the __imul__ method."""
    z2 *= z3
    assert z2.real == pytest.approx(0)
    assert z2.imag == pytest.approx(-2)


def test_truediv(z2: ComplexNumber, z3: ComplexNumber) -> None:
    """Test the __truediv__ method."""
    result = z2 / z3
    assert result.real == pytest.approx(-1)
    assert result.imag == pytest.approx(0)

    result2 = z2 / 2
    assert result2.real == pytest.approx(0.5)
    assert result2.imag == pytest.approx(0.5)

    with pytest.raises(ZeroDivisionError):
        _ = z2 / 0
    with pytest.raises(ZeroDivisionError):
        _ = z2 / ComplexNumber(0, 0)


def test_itruediv(z2: ComplexNumber, z3: ComplexNumber) -> None:
    """Test the __itruediv__ method."""
    z2 /= z3
    assert z2.real == pytest.approx(-1)
    assert z2.imag == pytest.approx(0)


def test_pow(z2: ComplexNumber) -> None:
    """Test the __pow__ method."""
    result = z2**2
    assert result.real == pytest.approx(0)
    assert result.imag == pytest.approx(2)

    result2 = z2**-2
    assert result2.real == pytest.approx(0)
    assert result2.imag == pytest.approx(-0.5)


def test_ipow(z2: ComplexNumber) -> None:
    """Test the __ipow__ method."""
    z2 **= 2
    assert z2.real == pytest.approx(0)
    assert z2.imag == pytest.approx(2)


def test_root(z6: ComplexNumber) -> None:
    """Test the root method."""
    result1, result2 = z6.root()
    assert result1.real == pytest.approx(1)
    assert result1.imag == pytest.approx(1)
    assert result2.real == pytest.approx(-1)
    assert result2.imag == pytest.approx(-1)


def test_eq(z1: ComplexNumber, z2: ComplexNumber) -> None:
    """Test the __eq__ method."""
    assert z1 == ComplexNumber(0, 0)
    assert z2 == ComplexNumber(1, 1)
    assert z1 != z2
    with pytest.raises(NotImplementedError):
        _ = z1 == 3


def test_pos(z1: ComplexNumber, z2: ComplexNumber) -> None:
    """Test the __pos__ method."""
    assert +z1 == z1
    assert +z2 == z2


def test_neg(z1: ComplexNumber, z2: ComplexNumber) -> None:
    """Test the __neg__ method."""
    assert -z1 == ComplexNumber(0, 0)
    assert -z2 == ComplexNumber(-1, -1)


def test_conjugate(z2: ComplexNumber) -> None:
    """Test the conjugate method."""
    assert z2.conjugate() == ComplexNumber(1, -1)


def test_polar(z2: ComplexNumber) -> None:
    """Test the polar method."""
    result = z2.polar()
    assert result["modulus"] == pytest.approx(2**0.5)
    assert result["argument"] == pytest.approx(pi / 4)


def test_to_cartesian() -> None:
    """Test the to_cartesian staticmethod."""
    result_real, result_imag = ComplexNumber.to_cartesian(2**0.5, pi / 4)
    assert result_real == pytest.approx(1.0)
    assert result_imag == pytest.approx(1.0)


def test_check_isinstance(z2: ComplexNumber) -> None:
    """Test the check_isinstance staticmethod."""
    assert ComplexNumber.check_isinstance(instance_type=ComplexNumber, value=z2, name="z2")
    with pytest.raises(TypeError):
        ComplexNumber.check_isinstance(instance_type=int, value=z2, name="z2")


def test_is_number() -> None:
    """Test the is_number staticmethod."""
    assert ComplexNumber.is_number(5)
    assert ComplexNumber.is_number(-5)
    assert ComplexNumber.is_number(5.0)
    assert ComplexNumber.is_number(-5.0)
    assert not ComplexNumber.is_number("5")


def test_check_geq() -> None:
    """Test the check_geq staticmethod."""
    assert ComplexNumber.check_geq(value=0, name="0")
    assert ComplexNumber.check_geq(value=2, name="2")
    with pytest.raises(ValueError):
        ComplexNumber.check_geq(value=-2, name="-2")


def test_check_gt() -> None:
    """Test the check_gt staticmethod."""
    assert ComplexNumber.check_gt(value=0.1, name="0.1")
    assert ComplexNumber.check_gt(value=2, name="2")
    with pytest.raises(ValueError):
        ComplexNumber.check_gt(value=0, name="0")
