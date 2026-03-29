import pytest

from code.finance.bank_account import BankAccount


@pytest.fixture
def empty_account():
    return BankAccount()


@pytest.fixture
def funded_account():
    """Account with balance 100."""
    return BankAccount(100)


@pytest.fixture
def transfer_pair():
    """Two accounts: 100 and 50, for transfer tests."""
    return BankAccount(100), BankAccount(50)
